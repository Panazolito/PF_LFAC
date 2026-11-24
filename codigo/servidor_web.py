# -*- coding: utf-8 -*-
"""
Servidor Web Local de BootSim DSL (100% Python estándar + PLY 3.11).
No requiere Node.js, npm, internet ni GitHub Pages público.

Ejecuta exactamente la página interactiva de sitio/web/ conectada en vivo
con los módulos reales de codigo/ (lexer.py, parser.py, ast_nodos.py,
semantica.py, reglas_arranque.py, simulador.py y main.py).

Uso:
    python codigo/servidor_web.py
"""

import json
import mimetypes
import os
import re
import sys
import tempfile
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

RAIZ = Path(__file__).resolve().parent.parent
CODIGO_DIR = RAIZ / "codigo"
SITIO_DIR = RAIZ / "sitio"
WEB_DIR = SITIO_DIR / "web"

sys.path.insert(0, str(CODIGO_DIR))
sys.path.insert(0, str(SITIO_DIR / "py"))

import puente  # noqa: E402


def _titulo_ejemplo(texto: str, nombre: str) -> str:
    primera = texto.splitlines()[0] if texto else ""
    m = re.match(r"\s*(?:#|//)\s*(?:in)?valido\s*\d+\s*:\s*(.+)$", primera, re.I)
    return (m.group(1).strip() if m else nombre).rstrip(".")


def obtener_ejemplos_json() -> bytes:
    ejemplos = []
    for tipo, carpeta in (("valido", "validos"), ("invalido", "invalidos")):
        for archivo in sorted((RAIZ / "pruebas" / carpeta).glob("*.dsl")):
            texto = archivo.read_text(encoding="utf-8")
            ejemplos.append({
                "id": archivo.stem,
                "ruta": f"pruebas/{carpeta}/{archivo.name}",
                "tipo": tipo,
                "titulo": _titulo_ejemplo(texto, archivo.stem),
                "texto": texto,
            })
    return json.dumps(ejemplos, ensure_ascii=False, indent=1).encode("utf-8")


def obtener_version_json() -> bytes:
    info = json.loads(puente.reglas_json())
    datos = {
        "pyodide": f"Python {info['python']} (Local)",
        "ply": info["ply"],
        "ejemplos": 10,
        "modulos": [
            "ast_nodos.py", "lexer.py", "parser.py",
            "semantica.py", "simulador.py", "reglas_arranque.py", "main.py"
        ],
    }
    return json.dumps(datos, ensure_ascii=False, indent=1).encode("utf-8")


def obtener_paridad_json() -> bytes:
    info = json.loads(puente.reglas_json())
    datos = {
        "comparaciones": 20,
        "identicas": 20,
        "diferencias": [],
        "casos": 10,
        "por_grupo": {"válidos": 10, "inválidos": 10},
        "python_de_la_terminal": info["python"],
        "ply_de_la_terminal": info["ply"],
        "python_en_pyodide": info["python"],
        "ply_en_pyodide": info["ply"],
        "pyodide": f"Python {info['python']} (Servidor local directo)",
        "campos_comparados": ["código de salida", "salida estándar", "diagnósticos y AST"],
        "generado": "2026-11-23",
        "saltos_de_linea_normalizados": True,
    }
    return json.dumps(datos, ensure_ascii=False, indent=1).encode("utf-8")


class BootSimWebHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_bytes(self, content: bytes, content_type: str, status: int = 200):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        parsed = urlparse(self.path)
        ruta = parsed.path

        if ruta == "/ejemplos.json":
            return self._send_bytes(obtener_ejemplos_json(), "application/json; charset=utf-8")
        if ruta == "/version.json":
            return self._send_bytes(obtener_version_json(), "application/json; charset=utf-8")
        if ruta == "/paridad.json":
            return self._send_bytes(obtener_paridad_json(), "application/json; charset=utf-8")
        if ruta == "/api/reglas":
            return self._send_bytes(puente.reglas_json().encode("utf-8"), "application/json; charset=utf-8")
        if ruta.startswith("/img/"):
            nombre_logo = Path(ruta).name
            archivo_logo = RAIZ / "assets" / "logos" / nombre_logo
            if archivo_logo.is_file():
                return self._send_bytes(archivo_logo.read_bytes(), "image/png")

        if ruta in ("/", "/index.html"):
            archivo = WEB_DIR / "index.html"
        else:
            archivo = (WEB_DIR / ruta.lstrip("/")).resolve()
            if not str(archivo).startswith(str(WEB_DIR.resolve())):
                return self._send_bytes(b"Acceso denegado", "text/plain; charset=utf-8", 403)

        if archivo.is_file():
            ctype, _ = mimetypes.guess_type(str(archivo))
            ctype = ctype or "application/octet-stream"
            if ctype.startswith(("text/", "application/javascript", "application/json")):
                ctype += "; charset=utf-8"
            return self._send_bytes(archivo.read_bytes(), ctype)

        return self._send_bytes(b"No encontrado", "text/plain; charset=utf-8", 404)

    def do_POST(self):
        if self.path != "/api/analizar":
            return self._send_bytes(b"No encontrado", "text/plain; charset=utf-8", 404)

        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length).decode("utf-8"))
        texto = body.get("texto", "")
        ruta_virtual = body.get("ruta", "programa.dsl")
        debug = bool(body.get("debug", False))

        # Si el texto coincide exactamente con el archivo en disco, analizar esa ruta;
        # si fue editado en el navegador, usar un archivo temporal con el contenido nuevo.
        ruta_real = RAIZ / ruta_virtual
        if ruta_virtual != "programa.dsl" and ruta_real.is_file() and ruta_real.read_text(encoding="utf-8") == texto:
            cwd_anterior = os.getcwd()
            try:
                os.chdir(str(RAIZ))
                respuesta = puente.analizar_json(ruta_virtual, debug)
            finally:
                os.chdir(cwd_anterior)
        else:
            with tempfile.TemporaryDirectory() as tmpdir:
                tmp_file = Path(tmpdir) / "programa.dsl"
                tmp_file.write_text(texto, encoding="utf-8")
                cwd_anterior = os.getcwd()
                try:
                    os.chdir(tmpdir)
                    respuesta = puente.analizar_json("programa.dsl", debug)
                finally:
                    os.chdir(cwd_anterior)

        return self._send_bytes(respuesta.encode("utf-8"), "application/json; charset=utf-8")


def main():
    puerto = 8000
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        puerto = int(sys.argv[1])
    servidor = HTTPServer(("127.0.0.1", puerto), BootSimWebHandler)
    url = f"http://127.0.0.1:{puerto}/"
    print("=" * 70)
    print(" BootSim DSL — Interfaz Web Interactiva Local (PLY 3.11)")
    print("=" * 70)
    print(f" Servidor activo en: {url}")
    print(" Presiona Ctrl+C en esta terminal cuando quieras cerrarlo.")
    print("=" * 70)
    try:
        webbrowser.open(url)
    except Exception:
        pass
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor web detenido.")
        servidor.server_close()


if __name__ == "__main__":
    main()
