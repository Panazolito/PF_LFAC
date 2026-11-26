# -*- coding: utf-8 -*-
"""
Servidor Web Local de BootSim DSL (100% Python estándar + PLY 3.11).
No requiere Node.js, npm ni conexión a internet.

Sirve la interfaz interactiva de sitio/web/ conectada en vivo con los módulos
reales de codigo/ (lexer.py, parser.py, ast_nodos.py, semantica.py,
reglas_arranque.py, simulador.py y main.py) en una sola pasada en memoria.

Uso:
    python codigo/servidor_web.py
"""

import json
import mimetypes
import re
import sys
import threading
import webbrowser
from datetime import date
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

RAIZ = Path(__file__).resolve().parent.parent
CODIGO_DIR = RAIZ / "codigo"
SITIO_DIR = RAIZ / "sitio"
WEB_DIR = (SITIO_DIR / "web").resolve()
PRUEBAS_DIR = (RAIZ / "pruebas").resolve()
LOGOS_DIR = (RAIZ / "assets" / "logos").resolve()

# Cota máxima de cuerpo JSON aceptado por POST /api/analizar (64 KB)
MAX_BODY_BYTES = 64 * 1024

CABECERA_CSP = (
    "default-src 'self'; "
    "img-src 'self' data:; "
    "style-src 'self' 'unsafe-inline'; "
    "script-src 'self' 'unsafe-inline'; "
    "worker-src 'self'; "
    "connect-src 'self'; "
    "base-uri 'none'; "
    "frame-ancestors 'none'"
)

sys.path.insert(0, str(CODIGO_DIR))
sys.path.insert(0, str(SITIO_DIR / "py"))

import lexer  # noqa: E402
import puente  # noqa: E402

_paridad_cache = None
_candado_paridad = threading.Lock()


def _resolver_en_directorio(base: Path, relativo: str):
    """Resuelve una ruta relativa asegurando que permanezca estrictamente dentro de base (mitiga CWE-22)."""
    if not isinstance(relativo, str) or not relativo:
        return None
    ruta_rel = Path(relativo)
    if ruta_rel.is_absolute():
        return None
    base_real = base.resolve()
    try:
        objetivo = (base_real / ruta_rel).resolve()
    except OSError:
        return None
    if not objetivo.is_relative_to(base_real):
        return None
    return objetivo


def _resolver_etiqueta_ejemplo(ruta_virtual: str, texto: str) -> str:
    """Solo conserva la ruta como etiqueta si apunta a un .dsl dentro de pruebas/ cuyo contenido coincide."""
    if not isinstance(ruta_virtual, str) or not ruta_virtual or ruta_virtual == "programa.dsl":
        return "programa.dsl"
    objetivo = _resolver_en_directorio(RAIZ, ruta_virtual)
    if objetivo is None or not objetivo.is_relative_to(PRUEBAS_DIR):
        return "programa.dsl"
    if objetivo.suffix.lower() != ".dsl" or not objetivo.is_file():
        return "programa.dsl"
    try:
        if objetivo.stat().st_size > MAX_BODY_BYTES:
            return "programa.dsl"
        contenido_disco = objetivo.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError):
        return "programa.dsl"
    if contenido_disco == lexer.normalizar_bom(texto):
        return objetivo.relative_to(RAIZ).as_posix()
    return "programa.dsl"


def _titulo_ejemplo(texto: str, nombre: str) -> str:
    primera = texto.splitlines()[0] if texto else ""
    m = re.match(r"\s*(?:#|//)\s*(?:in)?valido\s*\d+\s*:\s*(.+)$", primera, re.I)
    return (m.group(1).strip() if m else nombre).rstrip(".")


def obtener_ejemplos_json() -> bytes:
    ejemplos = []
    for tipo, carpeta in (("valido", "validos"), ("invalido", "invalidos")):
        for archivo in sorted((PRUEBAS_DIR / carpeta).glob("*.dsl")):
            texto = archivo.read_text(encoding="utf-8-sig")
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
    total_ejemplos = len(list((PRUEBAS_DIR / "validos").glob("*.dsl"))) + len(
        list((PRUEBAS_DIR / "invalidos").glob("*.dsl"))
    )
    datos = {
        "motor": f"Python {info['python']} (Servidor local)",
        "ply": info["ply"],
        "ejemplos": total_ejemplos,
        "modulos": [
            "ast_nodos.py", "lexer.py", "parser.py",
            "semantica.py", "simulador.py", "reglas_arranque.py", "main.py",
        ],
    }
    return json.dumps(datos, ensure_ascii=False, indent=1).encode("utf-8")


def obtener_paridad_json(forzar: bool = False) -> bytes:
    """Ejecuta una comparación real entre la CLI (main.main) y la API web (puente) sobre los casos oficiales."""
    global _paridad_cache
    with _candado_paridad:
        if _paridad_cache is not None and not forzar:
            return _paridad_cache

        info = json.loads(puente.reglas_json())
        archivos = [
            ("válidos", a) for a in sorted((PRUEBAS_DIR / "validos").glob("*.dsl"))
        ] + [
            ("inválidos", a) for a in sorted((PRUEBAS_DIR / "invalidos").glob("*.dsl"))
        ]

        comparaciones = 0
        identicas = 0
        diferencias = []
        por_grupo = {"válidos": 0, "inválidos": 0}

        for grupo, archivo in archivos:
            texto = archivo.read_text(encoding="utf-8-sig")
            ruta_cli = str(archivo)
            for debug in (False, True):
                comparaciones += 1
                por_grupo[grupo] += 1
                cod_cli, out_cli, err_cli = puente.ejecutar_cli(ruta_cli, debug)
                web_datos = json.loads(puente.analizar_texto_json(texto, ruta_cli, debug))
                mismo_codigo = cod_cli == web_datos["codigo"]
                misma_salida = out_cli.replace("\r\n", "\n") == web_datos["salida"].replace("\r\n", "\n")
                mismo_err = err_cli.replace("\r\n", "\n") == web_datos["stderr"].replace("\r\n", "\n")
                if mismo_codigo and misma_salida and mismo_err:
                    identicas += 1
                else:
                    diferencias.append({
                        "archivo": archivo.relative_to(RAIZ).as_posix(),
                        "debug": debug,
                        "codigo_cli": cod_cli,
                        "codigo_web": web_datos["codigo"],
                    })

        datos = {
            "comparaciones": comparaciones,
            "identicas": identicas,
            "diferencias": diferencias,
            "casos": len(archivos),
            "por_grupo": por_grupo,
            "python_de_la_terminal": info["python"],
            "ply_de_la_terminal": info["ply"],
            "python_en_web": info["python"],
            "ply_en_web": info["ply"],
            "motor": f"Python {info['python']} local + PLY {info['ply']}",
            "campos_comparados": ["código de salida", "salida estándar", "salida de errores"],
            "generado": date.today().isoformat(),
            "saltos_de_linea_normalizados": True,
        }
        _paridad_cache = json.dumps(datos, ensure_ascii=False, indent=1).encode("utf-8")
        return _paridad_cache


class BootSimWebHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_bytes(self, content: bytes, content_type: str, status: int = 200, cerrar: bool = False):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", CABECERA_CSP)
        if cerrar:
            self.send_header("Connection", "close")
            self.close_connection = True
        self.end_headers()
        self.wfile.write(content)
        self.wfile.flush()

    def _drenar_cuerpo_acotado(self, limite: int = 256 * 1024):
        """Drena de forma acotada bytes pendientes antes de cerrar para evitar TCP RST al responder 403/413/415."""
        raw_len = self.headers.get("Content-Length")
        if not raw_len:
            return
        try:
            restante = min(max(int(raw_len), 0), limite)
        except ValueError:
            return
        while restante > 0:
            trozo = self.rfile.read(min(8192, restante))
            if not trozo:
                break
            restante -= len(trozo)

    def _send_json_error(self, status: int, mensaje: str, drenar: bool = False):
        if drenar:
            self._drenar_cuerpo_acotado()
        cuerpo = json.dumps({"error": mensaje}, ensure_ascii=False).encode("utf-8")
        return self._send_bytes(cuerpo, "application/json; charset=utf-8", status, cerrar=True)

    def _origen_permitido(self) -> bool:
        """Bloquea peticiones POST provenientes de otros orígenes (mitiga CSRF local hacia 127.0.0.1)."""
        fetch_site = (self.headers.get("Sec-Fetch-Site") or "").strip().lower()
        if fetch_site and fetch_site not in ("same-origin", "none"):
            return False
        origin = (self.headers.get("Origin") or "").strip()
        if not origin:
            return True
        parsed = urlparse(origin)
        puerto_origen = parsed.port or (80 if parsed.scheme == "http" else 443)
        return (
            parsed.scheme == "http"
            and parsed.hostname in ("127.0.0.1", "localhost")
            and puerto_origen == self.server.server_port
        )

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
            relativo_img = ruta[len("/img/"):]
            archivo_logo = _resolver_en_directorio(LOGOS_DIR, relativo_img)
            if archivo_logo is None:
                return self._send_bytes(b"Acceso denegado", "text/plain; charset=utf-8", 403)
            if archivo_logo.is_file():
                ctype, _ = mimetypes.guess_type(str(archivo_logo))
                return self._send_bytes(archivo_logo.read_bytes(), ctype or "application/octet-stream")
            return self._send_bytes(b"No encontrado", "text/plain; charset=utf-8", 404)

        if ruta in ("/", "/index.html"):
            archivo = WEB_DIR / "index.html"
        else:
            archivo = _resolver_en_directorio(WEB_DIR, ruta.lstrip("/"))
            if archivo is None:
                return self._send_bytes(b"Acceso denegado", "text/plain; charset=utf-8", 403)

        if archivo.is_file():
            ctype, _ = mimetypes.guess_type(str(archivo))
            ctype = ctype or "application/octet-stream"
            if ctype.startswith(("text/", "application/javascript", "application/json")):
                ctype += "; charset=utf-8"
            return self._send_bytes(archivo.read_bytes(), ctype)

        return self._send_bytes(b"No encontrado", "text/plain; charset=utf-8", 404)

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api/analizar":
            return self._send_json_error(404, "Ruta no encontrada")

        if not self._origen_permitido():
            return self._send_json_error(403, "Origen no autorizado para /api/analizar", drenar=True)

        content_type = (self.headers.get("Content-Type") or "").split(";", 1)[0].strip().lower()
        if content_type != "application/json":
            return self._send_json_error(415, "Se requiere Content-Type: application/json", drenar=True)

        raw_length = self.headers.get("Content-Length")
        if raw_length is None:
            return self._send_json_error(400, "Falta la cabecera Content-Length")
        try:
            length = int(raw_length)
        except ValueError:
            return self._send_json_error(400, "Cabecera Content-Length inválida")
        if length <= 0:
            return self._send_json_error(400, "El cuerpo de la petición está vacío")
        if length > MAX_BODY_BYTES:
            return self._send_json_error(413, f"El tamaño máximo permitido es {MAX_BODY_BYTES} bytes", drenar=True)

        try:
            raw_body = self.rfile.read(length).decode("utf-8")
            body = json.loads(raw_body)
        except (UnicodeDecodeError, json.JSONDecodeError):
            return self._send_json_error(400, "Cuerpo JSON inválido o no codificado en UTF-8")

        if not isinstance(body, dict):
            return self._send_json_error(400, "El cuerpo debe ser un objeto JSON")

        texto = body.get("texto", "")
        ruta_virtual = body.get("ruta", "programa.dsl")
        debug = body.get("debug", False)
        if not isinstance(texto, str) or not isinstance(ruta_virtual, str) or not isinstance(debug, bool):
            return self._send_json_error(400, "Campos inválidos: 'texto' y 'ruta' deben ser cadenas y 'debug' booleano")

        etiqueta = _resolver_etiqueta_ejemplo(ruta_virtual, texto)
        respuesta = puente.analizar_texto_json(texto, etiqueta, debug)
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
