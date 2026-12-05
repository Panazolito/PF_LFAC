"""Pruebas de regresión para la validación semántica de BootSim DSL.

Se ejecutan con la biblioteca estándar, sin dependencias adicionales:

    python3 -m unittest discover -s tests -v
"""
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "codigo"))

import semantica  # noqa: E402


PROGRAMA_BASE = """POWER_ON;
CHECK_CPU {cpu};
CHECK_RAM {ram};
CHECK_DISK {disco} GPT;
RUN_POST;
SELECT_BOOT DISK;
LOAD_BOOTLOADER GRUB;
LOAD_KERNEL {kernel} TRUE;
START_OS;
"""


def validar(texto):
    return semantica.validar_texto(texto)


def reglas(resultado):
    if resultado.semantico is None:
        return []
    return [diagnostico.regla for diagnostico in resultado.semantico.errores]


class PruebasSemantica(unittest.TestCase):
    def test_kernel_vacio_solo_espacios_es_s7(self):
        texto = PROGRAMA_BASE.format(cpu=1, ram=1, disco=1, kernel='"   "')
        resultado = validar(texto)

        self.assertFalse(resultado.aceptado)
        self.assertEqual(reglas(resultado), ["S7"])
        self.assertIn("LOAD_KERNEL", resultado.semantico.errores[0].mensaje)

    def test_kernel_normal_sigue_aceptado(self):
        texto = PROGRAMA_BASE.format(cpu=1, ram=1, disco=1, kernel='" linux-6.1 "')
        resultado = validar(texto)

        self.assertTrue(resultado.aceptado, reglas(resultado))

    def test_invalido_04_reporta_s1_y_s4(self):
        texto = (RAIZ / "pruebas/invalidos/invalido_04.dsl").read_text(encoding="utf-8")

        self.assertEqual(reglas(validar(texto)), ["S1", "S4"])

    def test_invalido_05_reporta_s3_y_s2(self):
        texto = (RAIZ / "pruebas/invalidos/invalido_05.dsl").read_text(encoding="utf-8")

        self.assertEqual(reglas(validar(texto)), ["S3", "S3", "S2", "S2"])


if __name__ == "__main__":
    unittest.main()
