"""Clasificación del estado final a partir del resultado del motor Gran M.

El motor informa el estado del método (óptimo, infactible, no acotado). Este
módulo lo enriquece con dos señales que solo aparecen al terminar:

* ``multiples``: el análisis de sensibilidad detecta que la función objetivo es
  paralela a una restricción activa, así que hay más de un punto óptimo.
* ``degenerado``: alguna variable básica vale cero en el tablero final, así que
  el método puede dar pasos sin mejorar Z.

Ambas señales se calculan sin volver a resolver el problema.
"""

from __future__ import annotations

OPTIMO = "optimo"
MULTIPLES = "multiples"
DEGENERADO = "degenerado"

_ALIAS_OPTIMO = {OPTIMO, "óptimo"}


def variables_basicas_en_cero(resultado: dict) -> list[str]:
    """Nombres de las variables básicas cuyo lado derecho vale cero."""
    tablero = resultado.get("tableau_final") or {}
    nombres = tablero.get("variables_basicas") or []
    filas = tablero.get("filas_restricciones") or []
    return [
        nombre
        for nombre, fila in zip(nombres, filas)
        if fila.get("lado_derecho") == 0
    ]


def hay_degeneracion(resultado: dict) -> bool:
    """Indica si el tablero final tiene al menos una variable básica en cero."""
    return bool(variables_basicas_en_cero(resultado))


def clasificar(resultado: dict, optimos_multiples: bool = False) -> str:
    """Devuelve el estado final que se muestra en la interfaz.

    Si el problema es a la vez múltiple y degenerado, se informa ``multiples``
    porque cambia más la lectura de la solución; la degeneración se sigue
    viendo en la pestaña de sensibilidad.
    """
    estado = resultado.get("estado")
    if estado in _ALIAS_OPTIMO:
        if optimos_multiples:
            return MULTIPLES
        if hay_degeneracion(resultado):
            return DEGENERADO
        return OPTIMO
    return estado
