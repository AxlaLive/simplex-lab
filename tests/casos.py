"""Los siete casos de aceptación del taller.

Se declaran una sola vez para que los tests de estados, de casos completos y
cualquier verificación posterior trabajen sobre el mismo conjunto.
"""

from __future__ import annotations

CASOS = {
    "redundante": dict(
        nombre="Región con restricción redundante",
        sense="Maximizar",
        c=["50", "80"],
        A=[["2", "1"], ["1", "3"], ["0", "1"]],
        s=["≤", "≤", "≤"],
        b=["100", "90", "40"],
    ),
    "minimizacion": dict(
        nombre="Minimizar con =, ≥ y lado derecho negativo",
        sense="Minimizar",
        c=["4", "1"],
        A=[["3", "1"], ["4", "3"], ["-1", "-2"]],
        s=["=", "≥", "≥"],
        b=["3", "6", "-4"],
    ),
    "tres_variables": dict(
        nombre="Tres variables",
        sense="Maximizar",
        c=["3", "2", "5"],
        A=[["1", "2", "1"], ["3", "0", "2"], ["1", "4", "0"]],
        s=["≤", "≤", "≤"],
        b=["430", "460", "420"],
    ),
    "infactible": dict(
        nombre="Infactible",
        sense="Maximizar",
        c=["1", "1"],
        A=[["1", "1"], ["1", "1"]],
        s=["≤", "≥"],
        b=["2", "5"],
    ),
    "no_acotado": dict(
        nombre="No acotado",
        sense="Maximizar",
        c=["1", "1"],
        A=[["1", "-1"], ["-1", "1"]],
        s=["≤", "≤"],
        b=["1", "2"],
    ),
    "multiples": dict(
        nombre="Óptimos múltiples",
        sense="Maximizar",
        c=["2", "4"],
        A=[["1", "2"], ["1", "1"]],
        s=["≤", "≤"],
        b=["5", "4"],
    ),
    "degenerado": dict(
        nombre="Degenerado",
        sense="Maximizar",
        c=["3", "9"],
        A=[["1", "4"], ["1", "2"]],
        s=["≤", "≤"],
        b=["8", "4"],
    ),
}


def problema(clave: str) -> dict:
    """Copia el caso con la estructura que espera el motor."""
    caso = dict(CASOS[clave])
    caso.pop("nombre", None)
    caso["n"] = len(caso["c"])
    return caso
