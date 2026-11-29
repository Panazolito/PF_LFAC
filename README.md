# BootSim DSL — Proyecto Final LFAC (1IL-143)

**Simulación del sistema de arranque de una computadora mediante un Lenguaje Específico de Dominio (DSL) en PLY 3.11.**

* **Universidad Tecnológica de Panamá (UTP)** — Facultad de Ingeniería de Sistemas Computacionales (FISC)
* **Asignatura:** Lenguajes Formales, Autómatas y Compiladores (Grupo 1IL-143) — 2do Semestre 2026
* **Profesor:** Javier E. Sánchez Galán

<p align="left">
  <a href="https://panazolito.github.io/PF_LFAC/" target="_blank">
    <img src="https://img.shields.io/badge/▶_Probar_Simulador_Web_en_Vivo-BootSim_DSL-14B8C8?style=for-the-badge" alt="Probar Simulador Web BootSim DSL en vivo">
  </a>
</p>

> **Demo interactiva en línea (sin instalar nada):** [https://panazolito.github.io/PF_LFAC/](https://panazolito.github.io/PF_LFAC/) — Ejecuta el código real de `codigo/` con PLY 3.11 directamente en el navegador. También puedes abrirla localmente sin internet con `python codigo/servidor_web.py`.

---

## 1. Descripción General
**BootSim DSL** es un lenguaje específico de dominio (DSL externo) diseñado e implementado con **PLY (Python Lex-Yacc) 3.11** para describir, validar y simular en pantalla la secuencia de arranque de una computadora: encendido (`POWER_ON`), configuración de firmware (`BIOS`/`UEFI`), diagnóstico de hardware (`CHECK_CPU`, `CHECK_RAM`, `CHECK_DISK`, `RUN_POST`), selección de medio de arranque (`SELECT_BOOT`), carga del gestor (`LOAD_BOOTLOADER GRUB`), carga del kernel (`LOAD_KERNEL`), inicio del sistema operativo (`START_OS`), inspección (`SHOW_STATUS`) y recuperación ante fallos (`RESET_SYSTEM`).

## 2. Estructura del Paquete de Entrega
```text
PF_1IL143/
├── informe_tecnico.docx     # Informe técnico completo (Secciones 1 a 4 + Anexos A, B, C y D)
├── bitacora_ddr.docx        # Bitácora de Decisiones de Diseño (DDR-01 a DDR-08)
├── declaracion_ia.docx      # Declaración de uso de IA firmada por los 6 integrantes
├── video.txt                # Enlace al video de sustentación (7 a 15 minutos)
├── codigo/                  # Implementación modular del analizador e intérprete en PLY
│   ├── lexer.py             # Analizador léxico con cálculo de línea/columna y recuperación
│   ├── parser.py            # Analizador sintáctico LALR(1) y construcción del AST
│   ├── ast_nodos.py         # Definición de los 12 tipos de nodos del AST y patrón Visitante
│   ├── semantica.py         # Primera pasada sobre el AST: tabla de símbolos, tipos, límites y etapas
│   ├── reglas_arranque.py   # Máquina de estados (7 estados normales y 3 de fallo simulado)
│   ├── simulador.py         # Segunda pasada sobre el AST: simulación del arranque
│   ├── main.py              # Punto de entrada CLI con soporte para --debug
│   ├── servidor_web.py      # Servidor local Python para la interfaz web interactiva
│   ├── run / run.bat        # Scripts ejecutables para Linux/macOS y Windows
│   ├── requirements.txt     # Fija la dependencia ply==3.11
│   ├── README.md            # Instrucciones detalladas de ejecución
│   └── ply/                 # Copia local congelada de PLY 3.11
├── pruebas/
│   ├── validos/             # 5 programas correctos (valido_01.dsl a valido_05.dsl)
│   └── invalidos/           # 5 programas con errores léxicos, sintácticos y semánticos
├── reflexiones/             # Reflexiones individuales de los 6 integrantes
└── anexo_D_antlr/           # Extensión opcional (bono): gramática ANTLR 4 (BootSim.g4) y comparativa
```

## 3. Requisitos e Instalación
* **Python:** 3.10 o superior (desarrollado y probado en **Python 3.12.10**).
* **PLY 3.11 (entregable principal):** Incluido localmente en `codigo/ply/` y declarado en `codigo/requirements.txt`:
  ```powershell
  pip install -r codigo/requirements.txt
  ```
* **ANTLR 4 Runtime (solo para ejecutar la extensión opcional `anexo_D_antlr/`):**
  ```powershell
  pip install -r anexo_D_antlr/requirements_antlr.txt
  ```

## 4. Instrucciones de Ejecución
Desde la raíz del proyecto (`PF_1IL143`):

```powershell
# Ejecución normal de un programa válido
python codigo/main.py pruebas/validos/valido_01.dsl

# Ejecución con la opción --debug (muestra tokens, AST indentado, validación semántica y traza)
python codigo/main.py pruebas/validos/valido_01.dsl --debug

# Ejecución mediante el script lanzador (Windows o Linux/macOS/WSL)
codigo\run.bat pruebas\validos\valido_05.dsl
./codigo/run pruebas/validos/valido_05.dsl

# Abrir la Interfaz Web Interactiva en el navegador (http://127.0.0.1:8000/)
python codigo/servidor_web.py

# Ejecutar la extensión opcional de comparación con ANTLR 4 (Anexo D)
python anexo_D_antlr/ejecutar_antlr.py
```

> **Nota sobre el paquete de entrega oficial (`.zip`):** Conforme a la Sección 8 de las indicaciones, el `.zip` oficial incluye `informe_tecnico.docx`, `bitacora_ddr.docx`, `declaracion_ia.docx`, `video.txt`, `codigo/`, `pruebas/validos/`, `pruebas/invalidos/`, `reflexiones/` y `anexo_D_antlr/` (extensión opcional de ANTLR 4). Las carpetas `sitio/` y `assets/` dan soporte a la interfaz web interactiva local (`python codigo/servidor_web.py`) y a las capturas del repositorio.

## 5. Integrantes del Equipo (Grupo 1IL-143)
1. **Víctor Sánchez** (20-70-7342) — Gramática libre de contexto (EBNF), precedencia y `parser.py`
2. **Richard Smith** (8-998-2379) — Arquitectura BIOS/UEFI, especificación de tokens y `lexer.py`
3. **Juan González** (8-996-1703) — Diseño de nodos del AST (`ast_nodos.py`) y recorrido en dos pasadas
4. **Jorge González** (8-1002-2167) — Validación semántica (`semantica.py`), límites de hardware y análisis de errores
5. **Marc Chavarría** (4-826-1) — Simulador de máquina de estados (`simulador.py`, `reglas_arranque.py`) y batería de pruebas
6. **Alexandra Esteves** (20-70-7349) — Bitácora de decisiones (DDR), declaración de uso de IA y consolidación documental
