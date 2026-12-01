"""Pruebas de exactitud numérica.

El paso a paso debe mostrar fracciones y nunca decimales, incluso cuando el
usuario escribe decimales en la entrada.
"""

from __future__ import annotations

import unittest
from fractions import Fraction

from motor.gran_m import resolver_gran_m
from tests.casos import CASOS, problema
from visualizacion.formato import a_fraccion, fmt
from visualizacion.holguras import tabla_restricciones


class TestFormatoExacto(unittest.TestCase):

    def test_fraccion_se_conserva(self):
        self.assertEqual(fmt(Fraction(2, 5)), "2/5")
        self.assertEqual(fmt(Fraction(3380)), "3380")
        self.assertEqual(fmt(Fraction(-17, 5)), "-17/5")

    def test_no_pierde_precision_con_denominador_grande(self):
        self.assertEqual(fmt(Fraction(1, 9973)), "1/9973")

    def test_texto_decimal_se_convierte(self):
        self.assertEqual(fmt("2.5"), "5/2")
        self.assertEqual(a_fraccion("0.1"), Fraction(1, 10))

    def test_flotante_se_aproxima_a_la_fraccion_cercana(self):
        self.assertEqual(fmt(0.1), "1/10")


class TestTablaDeHolguras(unittest.TestCase):

    def _con_fracciones(self, clave: str) -> dict:
        caso = problema(clave)
        return {
            **caso,
            "c": [Fraction(v) for v in caso["c"]],
            "A": [[Fraction(v) for v in fila] for fila in caso["A"]],
            "b": [Fraction(v) for v in caso["b"]],
        }

    def test_caso_2_calcula_con_fracciones(self):
        p = self._con_fracciones("minimizacion")
        resultado = resolver_gran_m(p)
        tabla = tabla_restricciones(p, resultado["x"])
        self.assertEqual(list(tabla["Uso"]), ["3", "7", "-4"])
        self.assertEqual(list(tabla["Tipo"]), ["Igualdad", "Exceso", "Exceso"])
        self.assertEqual(list(tabla["Valor"]), ["0", "1", "0"])

    def test_entrada_con_decimales_sale_en_fracciones(self):
        p = {
            "sense": "Maximizar",
            "c": [Fraction(3), Fraction(2)],
            "A": [[Fraction(1), Fraction(1)], [Fraction(1), Fraction(0)]],
            "s": ["≤", "≤"],
            "b": [Fraction(5, 2), Fraction(3, 2)],
            "n": 2,
        }
        resultado = resolver_gran_m(p)
        self.assertEqual(fmt(resultado["Z"]), "13/2")
        tabla = tabla_restricciones(p, resultado["x"])
        self.assertNotIn(".", " ".join(tabla["Uso"]) + " ".join(tabla["Valor"]))


class TestPasoAPasoSinDecimales(unittest.TestCase):

    def test_ninguna_celda_ni_razon_con_decimales(self):
        for clave in CASOS:
            with self.subTest(caso=clave):
                resultado = resolver_gran_m(problema(clave))
                for paso in resultado["pasos"]:
                    for fila in paso["tablero"]:
                        for celda in fila:
                            self.assertNotIn(".", celda)
                    for razon in paso["razones"]:
                        self.assertNotIn(".", razon)


if __name__ == "__main__":
    unittest.main()
