# Registro de Cambios (CHANGELOG)

Todos los cambios notables en **BootSim DSL** se documentan en este archivo.

## [Sin publicar]

### Seguridad
- **Confinamiento de rutas (`CWE-22`) en `codigo/servidor_web.py`:** Se añadió `_resolver_en_directorio()` usando `Path.is_relative_to()` para archivos estáticos e imágenes y se confinó `_resolver_etiqueta_ejemplo()` exclusivamente a archivos `.dsl` dentro de `pruebas/`, eliminando la lectura arbitraria y el uso global de `os.chdir()`.
- **Protección de la API local (`CWE-352` / `CWE-400` / `CWE-20`):** Se incorporaron límites de tamaño en `POST /api/analizar` (`MAX_BODY_BYTES = 64 KB`, HTTP `413`), validación estricta de `Content-Type: application/json` (`415`), control de cabeceras `Origin`/`Sec-Fetch-Site` contra CSRF local (`403`), validación de esquema JSON (`400`) y cabeceras HTTP defensivas (`Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`).
- **Prevención de DoS en analizador e intérprete (`CWE-400` / `CWE-407`):**
  - Se eliminó la explosión algorítmica exponencial $O(2^d)$ en `codigo/semantica.py` al analizar bucles `REPEAT` con cantidad incierta en una sola pasada lineal $O(d)$ y acotar visitas mediante `MAX_VISITAS_SEMANTICA = 20000`.
  - Se limitaron los literales enteros en `codigo/lexer.py` a `MAX_DIGITOS_ENTERO = 18` dígitos significativos (evitando excepciones `ValueError` de Python 3.11+) y los resultados aritméticos en `codigo/semantica.py` y `codigo/simulador.py` a `±10^18`.
  - Se añadió `ErrorProfundidadAST` (`MAX_PROFUNDIDAD_AST = 200`) en `codigo/ast_nodos.py` y versiones iterativas de `recorrer()` y `formatear_arbol()`, evitando `RecursionError`.

### Cambiado
- **Animación deslizante del indicador del menú (`sitio/web/index.html`, `sitio/web/css/estilo.css`, `sitio/web/js/pagina.js`):** Se sustituyó el punto estático `::after` por un indicador único `#menu-indicador` (`.menu__indicador`) que se desliza horizontalmente con transición `transform .42s cubic-bezier(.22, 1, .36, 1)` calculada con `getBoundingClientRect()` al hacer clic en los enlaces de la cabecera o desplazarse entre secciones, ocultándose en menú móvil (`<= 960px`).

### Corregido
- **Script ejecutable Unix (`codigo/run`):** Se restauró el *shebang* `#!/usr/bin/env bash`, se convirtieron los finales de línea a `LF` (protegidos con `.gitattributes`) y se restableció el permiso ejecutable `100755` en Git.
- **Integridad de la interfaz web (`sitio/web/` y `codigo/servidor_web.py`):** Se restauraron `assets/logos/logo_utp.png` y `assets/logos/logo_fisc.png`, se eliminaron enlaces rotos a `fonts/`, `pyodide/`, `sitio/construir.py` y `paridad.mjs`, y se reemplazó `obtener_paridad_json()` por una comprobación real en vivo sobre los 10 programas oficiales (`20/20` ejecuciones con y sin `--debug`).
- **Análisis semántico de `REPEAT` (`codigo/semantica.py`):**
  - Desenrollado con detección de punto fijo en bucles de cantidad constante para detectar errores `S3` y `S6` a partir de la 3.ª iteración y conservar constantes válidas (evitando falsos positivos `S2`).
  - Intersección de símbolos y lecturas previas en bucles `REPEAT` de cantidad incierta para impedir la evasión de `S1` y `S2` cuando el ciclo se ejecuta `0` veces, detectando además pérdida de lecturas tras `RUN_POST` + `RESET_SYSTEM`.
- **Recuperación sintáctica y EOF (`codigo/parser.py`):** Se añadieron reglas de recuperación estructural para `IF/ELSE/ENDIF`, `REPEAT/ENDREPEAT` y `BEGIN/END` manteniendo `0` conflictos LALR(1) en PLY 3.11, se corrigió el cálculo de línea de EOF tras truncado léxico (`self.texto.count('\n') + 1`) y se protegió `analizar()` con `threading.Lock`.
- **Paridad UTF-8 BOM, consola Windows `cp850` y ejecución única (`codigo/lexer.py`, `codigo/main.py`, `sitio/py/puente.py`):** Se unificó la normalización del BOM inicial (`\ufeff`) entre CLI y Web, se evitó que `main.configurar_salida()` reconfigurara buffers en memoria bajo consolas OEM `cp850` (usando `io.StringIO` en `puente.ejecutar_cli` para evitar `net::ERR_EMPTY_RESPONSE` en `/paridad.json`), y se refactorizó `puente.analizar_texto_json()` sobre `main.ejecutar_texto()` para ejecutar el compilador una sola vez por petición.
