# -*- coding: utf-8 -*-
"""
Script de ejecución y comparación para la extensión opcional ANTLR 4 (Anexo D).
Analiza uno o todos los archivos .dsl de pruebas/ usando el lexer y parser
generados a partir de anexo_D_antlr/BootSim.g4 (ANTLR 4.9.3, target Python3).

Uso:
    python anexo_D_antlr/ejecutar_antlr.py                      # prueba los 10 archivos de pruebas/
    python anexo_D_antlr/ejecutar_antlr.py pruebas/validos/valido_01.dsl [--arbol]
"""

import glob
import os
import sys
from pathlib import Path

BASE_ANEXO = Path(__file__).resolve().parent
RAIZ = BASE_ANEXO.parent
sys.path.insert(0, str(BASE_ANEXO / "generado"))

from antlr4 import CommonTokenStream, InputStream  # noqa: E402
from antlr4.error.ErrorListener import ErrorListener  # noqa: E402
from BootSimLexer import BootSimLexer  # noqa: E402
from BootSimParser import BootSimParser  # noqa: E402


class RecolectorErrores(ErrorListener):
    """Captura todos los errores léxicos y sintácticos emitidos por ANTLR 4."""

    def __init__(self, fase: str):
        super().__init__()
        self.fase = fase
        self.errores = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        # ANTLR reporta columnas basadas en 0; sumamos 1 para comparar con PLY (base 1)
        self.errores.append(
            f"[ANTLR {self.fase}] línea {line}, columna {column + 1}: {msg}"
        )


def analizar_archivo(ruta: Path, mostrar_arbol: bool = False):
    texto = ruta.read_text(encoding="utf-8-sig")
    entrada = InputStream(texto)

    err_lex = RecolectorErrores("léxico")
    lexer = BootSimLexer(entrada)
    lexer.removeErrorListeners()
    lexer.addErrorListener(err_lex)

    flujo_tokens = CommonTokenStream(lexer)

    err_sin = RecolectorErrores("sintáctico")
    parser = BootSimParser(flujo_tokens)
    parser.removeErrorListeners()
    parser.addErrorListener(err_sin)

    arbol = parser.programa()
    errores = err_lex.errores + err_sin.errores

    rel = ruta.relative_to(RAIZ) if ruta.is_relative_to(RAIZ) else ruta
    print(f"=== {rel} ===")
    if errores:
        for e in errores:
            print(" ", e)
        print(f"Resultado ANTLR 4: RECHAZADO ({len(errores)} error(es) léxico/sintáctico)")
    else:
        print("Resultado ANTLR 4: ACEPTADO sintácticamente (0 errores léxicos/sintácticos)")
        if mostrar_arbol:
            print("Árbol de análisis (LISP):", arbol.toStringTree(recog=parser))
    print()
    return len(errores) == 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    args = sys.argv[1:]
    mostrar_arbol = "--arbol" in args
    rutas = [a for a in args if not a.startswith("-")]

    if rutas:
        ok = analizar_archivo(Path(rutas[0]).resolve(), mostrar_arbol=mostrar_arbol)
        return 0 if ok else 1

    print("=" * 74)
    print(" PRUEBA COMPARATIVA EN ANTLR 4 (Anexo D) SOBRE LOS 10 PROGRAMAS .DSL")
    print("=" * 74)
    archivos = sorted(
        [Path(p) for p in glob.glob(str(RAIZ / "pruebas" / "validos" / "*.dsl"))]
        + [Path(p) for p in glob.glob(str(RAIZ / "pruebas" / "invalidos" / "*.dsl"))]
    )
    for archivo in archivos:
        analizar_archivo(archivo, mostrar_arbol=mostrar_arbol)
    return 0


if __name__ == "__main__":
    sys.exit(main())
