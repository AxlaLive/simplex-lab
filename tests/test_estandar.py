"""Pruebas de la presentación de la forma estándar."""

from __future__ import annotations

import unittest

from motor.gran_m import resolver_gran_m
from tests.casos import problema
from visualizacion.estandar import agrupar_variables, como_texto, describir


class TestFormaEstandar(unittest.TestCase):

    def test_caso_1_solo_agrega_holguras(self):
        resultado = resolver_gran_m(problema("redundante"))
        estandar = describir(resultado["pasos"][0])
        self.assertEqual(estandar["objetivo"], "Z - 50x1 - 80x2 = 0")
        self.assertEqual(estandar["restricciones"][0], "2x1 + x2 + s1 = 100")
        self.assertEqual(estandar["variables"]["holguras"], ["s1", "s2", "s3"])
        self.assertEqual(estandar["variables"]["excesos"], [])
        self.assertEqual(estandar["variables"]["artificiales"], [])
        self.assertEqual(estandar["basicas"], ["s1", "s2", "s3"])

    def test_caso_2_agrega_excesos_y_artificiales(self):
        resultado = resolver_gran_m(problema("minimizacion"))
        estandar = describir(resultado["pasos"][0])
        self.assertIn("Me1", estandar["objetivo"])
        self.assertEqual(estandar["variables"]["excesos"], ["e1"])
        self.assertEqual(estandar["variables"]["artificiales"], ["a1", "a2"])
        self.assertIn("3x1 + x2 + a1 = 3", estandar["restricciones"])
        self.assertIn("4x1 + 3x2 - e1 + a2 = 6", estandar["restricciones"])
        self.assertEqual(estandar["basicas"], ["a1", "a2", "s1"])

    def test_caso_3_conserva_las_tres_variables(self):
        resultado = resolver_gran_m(problema("tres_variables"))
        estandar = describir(resultado["pasos"][0])
        self.assertEqual(estandar["variables"]["originales"], ["x1", "x2", "x3"])
        self.assertEqual(len(estandar["restricciones"]), 3)

    def test_texto_sin_signos_duplicados(self):
        for clave in ("redundante", "minimizacion", "tres_variables"):
            with self.subTest(clave=clave):
                resultado = resolver_gran_m(problema(clave))
                texto = como_texto(resultado["pasos"][0])
                self.assertNotIn("+-", texto)
                self.assertNotIn("-+", texto)
                self.assertNotIn("--", texto)

    def test_paso_sin_tablero_no_falla(self):
        estandar = describir(
            {"columnas": ["Z", "x1", "LD"], "filas": ["Z", "s1"], "tablero": []}
        )
        self.assertEqual(estandar["objetivo"], "")
        self.assertEqual(estandar["restricciones"], [])

    def test_agrupar_variables_ignora_extremos(self):
        grupos = agrupar_variables(["Z", "x1", "s1", "e1", "a1", "LD"])
        self.assertEqual(grupos["originales"], ["x1"])
        self.assertEqual(grupos["holguras"], ["s1"])
        self.assertEqual(grupos["excesos"], ["e1"])
        self.assertEqual(grupos["artificiales"], ["a1"])


if __name__ == "__main__":
    unittest.main()
