"""Problemas distintos de los siete del taller.

El docente va a evaluar con problemas nuevos, así que estas pruebas cubren
formas que los ejemplos no tocan: una sola variable, cuatro restricciones,
igualdades, más de dos variables, entrada con decimales y los estados
especiales combinados.
"""

from __future__ import annotations

import unittest
from fractions import Fraction

from motor.estados import clasificar
from motor.gran_m import resolver_gran_m
from motor.sensibilidad import analizar_sensibilidad
from visualizacion.grafico import geometria

NUEVOS = {
    "cuatro restricciones": dict(
        sense="Maximizar",
        c=["5", "4"],
        A=[["6", "4"], ["1", "2"], ["-1", "1"], ["0", "1"]],
        s=["≤", "≤", "≤", "≤"],
        b=["24", "6", "1", "2"],
    ),
    "minimizar con dos >=": dict(
        sense="Minimizar",
        c=["2", "3"],
        A=[["1", "1"], ["2", "1"]],
        s=["≥", "≥"],
        b=["4", "5"],
    ),
    "optimos multiples": dict(
        sense="Maximizar",
        c=["2", "2"],
        A=[["1", "1"], ["1", "0"], ["0", "1"]],
        s=["≤", "≤", "≤"],
        b=["4", "4", "4"],
    ),
    "degenerado": dict(
        sense="Maximizar",
        c=["2", "1"],
        A=[["1", "1"], ["1", "0"], ["0", "1"]],
        s=["≤", "≤", "≤"],
        b=["4", "2", "2"],
    ),
    "una variable": dict(
        sense="Maximizar",
        c=["3"],
        A=[["1"], ["1"]],
        s=["≤", "≥"],
        b=["5", "1"],
    ),
    "sistema de igualdades": dict(
        sense="Minimizar",
        c=["1", "1"],
        A=[["1", "1"], ["2", "-1"]],
        s=["=", "="],
        b=["4", "2"],
    ),
    "lado derecho negativo": dict(
        sense="Maximizar",
        c=["1", "2"],
        A=[["1", "1"], ["-1", "-1"]],
        s=["≤", "≤"],
        b=["10", "-2"],
    ),
    "entrada decimal": dict(
        sense="Maximizar",
        c=["1.5", "2.5"],
        A=[["1", "1"], ["1", "0"]],
        s=["≤", "≤"],
        b=["3.5", "1.5"],
    ),
    "no acotado con tres variables": dict(
        sense="Maximizar",
        c=["1", "1", "0"],
        A=[["1", "-1", "0"], ["-1", "1", "0"], ["0", "0", "1"]],
        s=["≤", "≤", "≤"],
        b=["1", "1", "5"],
    ),
    "infactible por igualdades": dict(
        sense="Maximizar",
        c=["1", "1"],
        A=[["1", "1"], ["1", "1"]],
        s=["=", "="],
        b=["2", "5"],
    ),
    "tres variables con igualdad": dict(
        sense="Minimizar",
        c=["1", "2", "3"],
        A=[["1", "1", "1"], ["1", "0", "0"], ["0", "1", "0"]],
        s=["=", "≤", "≤"],
        b=["10", "4", "4"],
    ),
}

ESPERADOS = {
    "cuatro restricciones": ("optimo", "optimo"),
    "minimizar con dos >=": ("optimo", "optimo"),
    "optimos multiples": ("optimo", "multiples"),
    "degenerado": ("optimo", "degenerado"),
    "una variable": ("optimo", "optimo"),
    "sistema de igualdades": ("optimo", "optimo"),
    "lado derecho negativo": ("optimo", "optimo"),
    "entrada decimal": ("optimo", "optimo"),
    "no acotado con tres variables": ("no_acotado", "no_acotado"),
    "infactible por igualdades": ("infactible", "infactible"),
    "tres variables con igualdad": ("optimo", "optimo"),
}


def _problema(clave: str) -> dict:
    caso = NUEVOS[clave]
    return {
        "sense": caso["sense"],
        "n": len(caso["c"]),
        "c": [Fraction(v) for v in caso["c"]],
        "A": [[Fraction(v) for v in fila] for fila in caso["A"]],
        "s": list(caso["s"]),
        "b": [Fraction(v) for v in caso["b"]],
    }


def _cumple_todas(p: dict, x: list) -> tuple[bool, str]:
    for fila, signo, lado in zip(p["A"], p["s"], p["b"]):
        izquierda = sum((aj * xj for aj, xj in zip(fila, x)), Fraction(0))
        if signo == "≤" and izquierda > lado:
            return False, f"{izquierda} > {lado}"
        if signo == "≥" and izquierda < lado:
            return False, f"{izquierda} < {lado}"
        if signo == "=" and izquierda != lado:
            return False, f"{izquierda} != {lado}"
    return True, ""


class TestProblemasNuevos(unittest.TestCase):

    def test_estado_y_etiqueta(self):
        for clave, (estado, etiqueta) in ESPERADOS.items():
            with self.subTest(caso=clave):
                p = _problema(clave)
                resultado = resolver_gran_m(p)
                sensibilidad = analizar_sensibilidad(p, resultado)
                multiples = bool(sensibilidad.get("optimos_multiples"))
                self.assertEqual(resultado["estado"], estado)
                self.assertEqual(clasificar(resultado, multiples), etiqueta)

    def test_las_soluciones_son_factibles_y_calculan_bien_z(self):
        for clave, (estado, _) in ESPERADOS.items():
            if estado != "optimo":
                continue
            with self.subTest(caso=clave):
                p = _problema(clave)
                resultado = resolver_gran_m(p)
                cumple, detalle = _cumple_todas(p, resultado["x"])
                self.assertTrue(cumple, detalle)
                z = sum(
                    (c * x for c, x in zip(p["c"], resultado["x"])), Fraction(0)
                )
                self.assertEqual(z, resultado["Z"])

    def test_coincide_con_el_metodo_grafico_con_dos_variables(self):
        for clave, (estado, _) in ESPERADOS.items():
            p = _problema(clave)
            if p["n"] != 2 or estado != "optimo":
                continue
            with self.subTest(caso=clave):
                resultado = resolver_gran_m(p)
                grafico = geometria(p)
                self.assertAlmostEqual(
                    float(resultado["Z"]), grafico["Z"], places=6
                )

    def test_caso_decimal_conserva_fracciones(self):
        p = _problema("entrada decimal")
        resultado = resolver_gran_m(p)
        self.assertEqual(resultado["Z"], Fraction(35, 4))
        self.assertEqual(resultado["x"], [Fraction(0), Fraction(7, 2)])


if __name__ == "__main__":
    unittest.main()
