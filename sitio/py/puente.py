"""Puente entre la interfaz web local y el analizador BootSim DSL.

No reimplementa ninguna regla: invoca directamente a main.py y a los módulos
reales (lexer, parser, ast_nodos, semantica y simulador) en una sola pasada en
memoria, sin mutar el directorio de trabajo ni ejecutar doblemente el programa.
"""
import io
import json
import sys
import threading

import ast_nodos
import lexer
import main as programa_principal
import reglas_arranque as reglas
import semantica
import simulador

_candado_cli = threading.Lock()


def _valor(v):
    """convierte un valor del programa a un tipo serializable en JSON."""
    return v if isinstance(v, (bool, int, str)) or v is None else str(v)


def ejecutar_cli(ruta, debug):
    """ejecuta main.main sobre un archivo y devuelve (codigo de salida, stdout, stderr)."""
    with _candado_cli:
        salida = io.StringIO(newline='')
        errores = io.StringIO(newline='')
        anteriores = sys.stdout, sys.stderr
        sys.stdout, sys.stderr = salida, errores
        try:
            codigo = programa_principal.main([ruta] + (['--debug'] if debug else []))
        finally:
            sys.stdout, sys.stderr = anteriores
        return codigo, salida.getvalue(), errores.getvalue()


def ejecutar_cli_json(ruta, debug):
    codigo, salida, errores = ejecutar_cli(ruta, bool(debug))
    return json.dumps({'codigo': codigo, 'salida': salida, 'errores': errores}, ensure_ascii=False)


def _diagnostico(clase, regla, linea, columna, mensaje):
    return {'clase': clase, 'regla': regla, 'linea': linea, 'columna': columna, 'mensaje': mensaje}


def _resultado_vacio(codigo, salida, stderr):
    return {
        'codigo': codigo, 'salida': salida, 'stderr': stderr, 'tokens': [], 'errores': [], 'avisos': [],
        'arbol': None, 'arbol_parcial': False, 'simbolos': '', 'semantica_hecha': False, 'pasos_minimos': None,
        'eventos': [], 'simulado': False,
    }


def _construir_datos(codigo, salida, stderr, texto, proceso, tokens_existentes=None):
    resultado = _resultado_vacio(codigo, salida, stderr)
    if proceso is None:
        return resultado

    tokens = tokens_existentes if tokens_existentes is not None else lexer.tokenizar(texto)[0]
    resultado['tokens'] = [{'tipo': t.tipo, 'valor': _valor(t.valor), 'linea': t.linea, 'columna': t.columna} for t in tokens]

    analisis = proceso.analisis
    sintactico = analisis.sintactico
    for e in sintactico.errores_lexicos:
        resultado['errores'].append(_diagnostico('léxico', None, e.linea, e.columna, e.mensaje))
    for e in sintactico.errores_sintacticos:
        resultado['errores'].append(_diagnostico('sintáctico', None, e.linea, e.columna, e.mensaje))
    if sintactico.arbol_parcial is not None:
        resultado['arbol'] = ast_nodos.formatear_arbol(sintactico.arbol_parcial)
        resultado['arbol_parcial'] = not sintactico.sin_errores
    if analisis.semantico is not None:
        sem = analisis.semantico
        resultado['semantica_hecha'] = True
        for d in sem.errores:
            resultado['errores'].append(_diagnostico('semántico', d.regla, d.linea, d.columna, d.mensaje))
        for d in sem.avisos:
            resultado['avisos'].append(_diagnostico('aviso', d.regla, d.linea, d.columna, d.mensaje))
        resultado['simbolos'] = semantica.formatear_simbolos(sem.simbolos)
        resultado['pasos_minimos'] = sem.pasos_minimos

    sim = proceso.simulacion
    if sim is not None:
        resultado['simulado'] = True
        resultado['eventos'] = [{
            'linea': e.linea, 'columna': e.columna, 'comando': e.comando, 'tipo': e.tipo, 'mensaje': e.mensaje,
            'antes': e.estado_antes, 'despues': e.estado_despues, 'texto': simulador.formatear_evento(e),
        } for e in sim.eventos]
        resultado['resumen'] = {
            'estado_final': sim.estado_final, 'pasos': sim.pasos, 'fallos': sim.errores_simulados, 'rechazados': sim.rechazados,
            'termino_en_error': sim.termino_en_error,
            'variables': {k: _valor(v) for k, v in sorted(sim.variables.items())},
            'error_ejecucion': None if sim.error_ejecucion is None else
            {'linea': sim.error_ejecucion.linea, 'columna': sim.error_ejecucion.columna, 'mensaje': sim.error_ejecucion.mensaje},
        }
    return resultado


def analizar_texto_json(texto, ruta_mostrar='programa.dsl', debug=False):
    """analiza texto en memoria en una sola pasada, generando la salida exacta de la CLI y los datos estructurados."""
    texto_norm = lexer.normalizar_bom(texto)
    salida = io.StringIO()
    errores_cli = io.StringIO()
    codigo, proceso, tokens_debug = programa_principal.ejecutar_texto(
        texto_norm, ruta_mostrar, bool(debug), out=salida, err=errores_cli
    )
    datos = _construir_datos(codigo, salida.getvalue(), errores_cli.getvalue(), texto_norm, proceso, tokens_debug)
    return json.dumps(datos, ensure_ascii=False)


def analizar_json(ruta, debug):
    """analiza un archivo en disco en una sola pasada y devuelve JSON con la salida CLI y los datos estructurados."""
    try:
        texto = programa_principal.leer_archivo(ruta)
    except programa_principal.ErrorDeArchivo as error:
        return json.dumps(
            _resultado_vacio(programa_principal.ARCHIVO, '', f'error de archivo: {error}\n'),
            ensure_ascii=False,
        )
    return analizar_texto_json(texto, ruta, bool(debug))


def reglas_json():
    """las tablas del lenguaje, leidas del codigo (no copiadas a mano), para la seccion de referencia."""
    return json.dumps({
        'estados_normales': list(reglas.ESTADOS_NORMALES),
        'estados_error': list(reglas.ESTADOS_ERROR),
        'transiciones': {k: list(v) for k, v in reglas.TRANSICIONES.items()},
        'comandos_libres': list(reglas.COMANDOS_LIBRES),
        'argumentos': {k: [list(a) if isinstance(a, tuple) else a for a in v] for k, v in reglas.ARGUMENTOS.items()},
        'limites': {k: list(v) for k, v in reglas.LIMITES.items()},
        'max_pasos': reglas.MAX_PASOS,
        'max_repeat': reglas.MAX_REPEAT,
        'palabras': {'comandos': list(lexer.COMANDOS), 'control': list(lexer.CONTROL), 'logicas': list(lexer.LOGICAS),
                     'opciones': list(lexer.OPCIONES)},
        'python': sys.version.split()[0],
        'ply': __import__('ply').__version__,
        'plataforma': sys.platform,
    }, ensure_ascii=False)
