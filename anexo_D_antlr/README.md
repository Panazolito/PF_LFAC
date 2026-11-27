# Anexo D — Extensión Opcional: Comparación con ANTLR 4 (BootSim DSL)

Esta carpeta contiene la traducción equivalente de la gramática de **BootSim DSL** a **ANTLR 4** (`BootSim.g4`), el código Python generado por el compilador de ANTLR (`generado/`) y el script de ejecución comparativa (`ejecutar_antlr.py`).

> **Nota importante:** El entregable principal del proyecto está construido íntegramente con **PLY 3.11** en `codigo/`. Esta carpeta corresponde exclusivamente al ejercicio comparativo opcional de la sección 7.

## Contenido
* `BootSim.g4`: Gramática léxica y sintáctica equivalente en formato ANTLR 4 (12 comandos, 35 palabras reservadas, estructuras `IF/THEN/ELSE/ENDIF`, `REPEAT/TIMES/ENDREPEAT`, `BEGIN/END` y los 8 niveles de precedencia, incluyendo relacionales no asociativos mediante regla dedicada `exprRel`).
* `generado/`: Archivos generados automáticamente con `antlr-4.9.3-complete.jar -Dlanguage=Python3 -visitor BootSim.g4` (`BootSimLexer.py`, `BootSimParser.py`, `BootSimVisitor.py`, `BootSimListener.py`).
* `ejecutar_antlr.py`: Ejecuta el analizador generado por ANTLR 4 sobre los 10 programas de `pruebas/validos/` y `pruebas/invalidos/`.
* `requirements_antlr.txt`: Fija la versión del runtime de Python usada (`antlr4-python3-runtime==4.9.3`).

## Cómo ejecutarlo
```powershell
pip install -r anexo_D_antlr/requirements_antlr.txt
python anexo_D_antlr/ejecutar_antlr.py
python anexo_D_antlr/ejecutar_antlr.py pruebas/validos/valido_01.dsl --arbol
```
