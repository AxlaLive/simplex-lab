"""Pruebas de la clasificación del estado final.

Verifican los dos casos que el motor Gran M resuelve correctamente pero no
etiqueta: óptimos múltiples (caso 6) y solución degenerada (caso 7).
"""

from __future__ import annotations

import unittest
from fractions import Fraction

from motor.estados import clasificar, hay_degeneracion, variables_basicas_en_cero
from motor.gran_m import resolver_gran_m
from motor.sensibilidad import analizar_sensibilidad
from tests.casos import problema


def _resolver(clave: str) -> tuple[dict, bool]:
    caso = problema(clave)
    resultado = resolver_gran_m(caso)
    sensibilidad = analizar_sensibilidad(caso, resultado)
    return resultado, bool(sensibilidad.get("optimos_multiples"))


class TestClasificarEstado(unittest.TestCase):

    def test_caso_redundante_sigue_siendo_optimo(self):
        resultado, multiples = _resolver("redundante")
        self.assertEqual(resultado["estado"], "optimo")
        self.assertEqual(clasificar(resultado, multiples), "optimo")

    def test_caso_minimizacion_sigue_siendo_optimo(self):
        resultado, multiples = _resolver("minimizacion")
        self.assertEqual(clasificar(resultado, multiples), "optimo")

    def test_caso_tres_variables_sigue_siendo_optimo(self):
        resultado, multiples = _resolver("tres_variables")
        self.assertEqual(clasificar(resultado, multiples), "optimo")

    def test_caso_multiples_se_detecta(self):
        resultado, multiples = _resolver("multiples")
        self.assertTrue(multiples)
        self.assertEqual(clasificar(resultado, multiples), "multiples")

    def test_caso_degenerado_se_detecta(self):
        resultado, multiples = _resolver("degenerado")
        self.assertEqual(resultado["estado"], "optimo")
        self.assertEqual(variables_basicas_en_cero(resultado), ["x1"])
        self.assertTrue(hay_degeneracion(resultado))
        self.assertEqual(clasificar(resultado, multiples), "degenerado")

    def test_casos_no_optimos_pasan_sin_cambios(self):
        for clave, esperado in (("infactible", "infactible"), ("no_acotado", "no_acotado")):
            with self.subTest(clave=clave):
                resultado, multiples = _resolver(clave)
                self.assertEqual(clasificar(resultado, multiples), esperado)

    def test_sin_tablero_final_no_falla(self):
        self.assertEqual(clasificar({"estado": "optimo"}, False), "optimo")
        self.assertFalse(hay_degeneracion({}))

    def test_multiples_tiene_prioridad_sobre_degenerado(self):
        resultado = {
            "estado": "optimo",
            "tableau_final": {
                "variables_basicas": ["x1"],
                "filas_restricciones": [{"lado_derecho": Fraction(0)}],
            },
        }
        self.assertEqual(clasificar(resultado, True), "multiples")
        self.assertEqual(clasificar(resultado, False), "degenerado")

    def test_variable_no_basica_en_cero_no_marca_degeneracion(self):
        resultado = {
            "estado": "optimo",
            "tableau_final": {
                "variables_basicas": ["x2"],
                "filas_restricciones": [{"lado_derecho": Fraction(5, 2)}],
            },
        }
        self.assertEqual(variables_basicas_en_cero(resultado), [])
        self.assertEqual(clasificar(resultado, False), "optimo")


if __name__ == "__main__":
    unittest.main()
