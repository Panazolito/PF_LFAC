# BootSim DSL — Guía de Ejecución del Código (`codigo/`)

Este directorio contiene la implementación modular del analizador léxico, analizador sintáctico LALR(1), Árbol de Sintaxis Abstracta (AST), validador semántico y simulador de arranque para **BootSim DSL**, desarrollado en **Python 3.12.10** utilizando exclusivamente **PLY 3.11**.

## 1. Archivos del Analizador
* `lexer.py`: Analizador léxico en PLY. Reconoce los 12 comandos del dominio, 35 palabras reservadas en mayúsculas, identificadores, enteros, cadenas, operadores y comentarios (`#` y `//`), reportando errores léxicos con línea y columna exactas y recuperación vía `t.lexer.skip(1)`.
* `parser.py`: Analizador sintáctico LALR(1) en PLY (94 estados, 0 conflictos shift/reduce y 0 reduce/reduce). Construye el AST y aplica recuperación de errores mediante `sentencia : error PUNTOYCOMA` con `p.parser.errok()`.
* `ast_nodos.py`: Define las 12 clases `@dataclass(kw_only=True)` del AST (`Programa`, `Asignar`, `Comando`, `Si`, `Repetir`, `Bloque`, `BinOp`, `UnOp`, `Literal`, `Variable`, `Opcion`, `Invalida`), el patrón `Visitante` y la impresión indentada (`formatear_arbol`).
* `semantica.py`: Primera pasada independiente sobre el AST. Verifica variables no declaradas (`S1`), orden de etapas del arranque (`S2`), límites de hardware (`S3`: CPU 1–64 núcleos, RAM 0–1024 GB, disco 0–16384 GB, `REPEAT` 0–1000), compatibilidad de tipos (`S4`), compatibilidad firmware/esquema (`S5`), división entre cero (`S6`), argumentos (`S7`) y cota de 10 000 pasos (`S8`).
* `reglas_arranque.py`: Define las transiciones entre los 7 estados normales (`APAGADO`, `ENCENDIDO`, `POST_OK`, `DISPOSITIVO_ELEGIDO`, `GESTOR_CARGADO`, `KERNEL_CARGADO`, `SO_ACTIVO`) y los 3 estados de fallo simulado (`ERROR_POST`, `ERROR_ARRANQUE`, `KERNEL_PANIC`).
* `simulador.py`: Segunda pasada sobre el AST. Ejecuta únicamente programas libres de errores léxicos, sintácticos y semánticos.
* `main.py`: Punto de entrada desde línea de comandos (`--debug`, `--help`).
* `ply/`: Copia local de PLY 3.11.
* `requirements.txt`: Fija `ply==3.11`.
* `run` y `run.bat`: Scripts ejecutables para sistemas Unix y Windows.

## 2. Comandos de Ejecución

Desde la raíz del proyecto (`PF_1IL143`):
```powershell
python codigo/main.py pruebas/validos/valido_01.dsl
python codigo/main.py pruebas/validos/valido_01.dsl --debug

# Abrir la interfaz web interactiva local en el navegador (http://127.0.0.1:8000/)
python codigo/servidor_web.py
```

Desde dentro de la carpeta `codigo/`:
```powershell
python main.py ../pruebas/validos/valido_01.dsl
python main.py ../pruebas/validos/valido_01.dsl --debug
```

## 3. Pruebas Obligatorias (`pruebas/`)
* **5 Programas Válidos (`pruebas/validos/`):**
  * `valido_01.dsl`: Secuencia completa desde `POWER_ON` hasta `SO_ACTIVO` con comentarios `#` y `//`.
  * `valido_02.dsl`: Declaración de variables (`SET`), expresiones aritméticas, relacionales y booleanas con precedencia.
  * `valido_03.dsl`: Condicionales `IF/THEN/ELSE/ENDIF` anidados y bloques `BEGIN/END`.
  * `valido_04.dsl`: Ciclos `REPEAT/TIMES/ENDREPEAT` anidados y con 0 iteraciones.
  * `valido_05.dsl`: Fallo de arranque simulado (`BIOS` con `GPT` -> `ERROR_ARRANQUE`) y recuperación con `RESET_SYSTEM`.
* **5 Programas Inválidos (`pruebas/invalidos/`):**
  * `invalido_01.dsl`: Error léxico (carácter `@` inválido en línea 3, columna 13).
  * `invalido_02.dsl`: Error sintáctico (instrucción `CHECK_DISK 512;` incompleta sin esquema `MBR`/`GPT`).
  * `invalido_03.dsl`: Error sintáctico de estructura (`REPEAT` sin cierre `ENDREPEAT`).
  * `invalido_04.dsl`: Errores semánticos de variable no declarada (`S1`) y suma de tipos incompatibles entero + booleano (`S4`).
  * `invalido_05.dsl`: Errores semánticos de límites de hardware fuera de rango (`S3`: CPU 100 núcleos, RAM 2048 GB) y etapas fuera de orden (`S2`).
