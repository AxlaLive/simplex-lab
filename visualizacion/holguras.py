"""Holguras y excesos de la solución sobre cada restricción.

Se calcula en aritmética de fracciones para que la tabla no muestre decimales y
para que coincida exactamente con los valores del motor.
"""

from __future__ import annotations

from fractions import Fraction

import pandas as pd

from visualizacion.formato import a_fraccion, fmt

COLUMNAS = ["Restricción", "Uso", "Tipo", "Valor"]


def tabla_restricciones(p: dict, x: list) -> pd.DataFrame:
    """Evalúa cada restricción en la solución y calcula holgura o exceso."""
    filas = []
    for i, (a, b, signo) in enumerate(zip(p["A"], p["b"], p["s"]), 1):
        uso = sum(
            (a_fraccion(aj) * a_fraccion(xj) for aj, xj in zip(a, x)),
            Fraction(0),
        )
        lado_derecho = a_fraccion(b)
        if signo == "≤":
            filas.append((f"R{i}", fmt(uso), "Holgura", fmt(lado_derecho - uso)))
        elif signo == "≥":
            filas.append((f"R{i}", fmt(uso), "Exceso", fmt(uso - lado_derecho)))
        else:
            filas.append((f"R{i}", fmt(uso), "Igualdad", "0"))
    return pd.DataFrame(filas, columns=COLUMNAS)
