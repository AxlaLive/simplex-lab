"""Formato numérico exacto.

Todo el proyecto trabaja con ``Fraction``. Estos helpers convierten a texto sin
pasar por decimales y sin perder exactitud cuando el valor ya es una fracción.
"""

from __future__ import annotations

from fractions import Fraction


def a_fraccion(v) -> Fraction:
    """Convierte un valor a fracción exacta.

    Las fracciones y los enteros se conservan tal cual. Los textos se interpretan
    con la sintaxis de ``Fraction`` (acepta "2/5" y "2.5"). Un flotante se
    aproxima con denominador acotado, porque ya viene con ruido binario.
    """
    if isinstance(v, Fraction):
        return v
    if isinstance(v, float):
        return Fraction(v).limit_denominator(1000)
    return Fraction(v)


def fmt(v) -> str:
    """Formatea un número como fracción exacta, sin decimales."""
    f = a_fraccion(v)
    if f.denominator == 1:
        return str(f.numerator)
    return f"{f.numerator}/{f.denominator}"
