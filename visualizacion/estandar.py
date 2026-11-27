"""Presentación de la forma estándar del problema.

El primer paso que devuelve el motor ya es el tablero de la forma estándar: sus
columnas son las variables originales, más las holguras, los excesos y las
artificiales que el método agregó, y su fila Z incluye la penalización M.

Este módulo traduce ese tablero a ecuaciones legibles. No resuelve nada ni
repite la conversión: solo presenta lo que el motor ya calculó.
"""

from __future__ import annotations


def agrupar_variables(columnas: list[str]) -> dict[str, list[str]]:
    """Separa las columnas del tablero según el tipo de variable."""
    grupos = {"originales": [], "holguras": [], "excesos": [], "artificiales": []}
    for nombre in columnas:
        if nombre in ("Z", "LD"):
            continue
        prefijo = nombre[0]
        if prefijo == "s":
            grupos["holguras"].append(nombre)
        elif prefijo == "e":
            grupos["excesos"].append(nombre)
        elif prefijo == "a":
            grupos["artificiales"].append(nombre)
        else:
            grupos["originales"].append(nombre)
    return grupos


def _coeficiente_var(coef: str, var: str) -> str:
    """Une un coeficiente con su variable, sin mostrar el 1 innecesario."""
    if coef == "1":
        return var
    if coef == "-1":
        return f"-{var}"
    if "M" in coef and coef not in ("M", "-M"):
        return f"({coef}){var}"
    return f"{coef}{var}"


def _unir_terminos(terminos: list[str]) -> str:
    """Encadena los términos cuidando que el signo no se duplique."""
    if not terminos:
        return "0"
    salida = terminos[0]
    for termino in terminos[1:]:
        if termino.startswith("-"):
            salida += f" - {termino[1:]}"
        else:
            salida += f" + {termino}"
    return salida


def _ecuacion(
    valores: list[str],
    variables: list[str],
    lado_derecho: str,
    prefijo: str = "",
) -> str:
    terminos = [
        _coeficiente_var(coef, var)
        for coef, var in zip(valores, variables)
        if coef != "0"
    ]
    if prefijo:
        terminos.insert(0, prefijo)
    return f"{_unir_terminos(terminos)} = {lado_derecho}"


def describir(paso: dict) -> dict:
    """Devuelve la forma estándar de un paso, lista para mostrar."""
    columnas = list(paso["columnas"])
    variables = columnas[1:-1]
    tablero = paso["tablero"]
    variables_por_tipo = agrupar_variables(columnas)
    if not tablero:
        return {
            "objetivo": "",
            "restricciones": [],
            "variables": variables_por_tipo,
            "basicas": [],
        }
    return {
        "objetivo": _ecuacion(tablero[0][1:-1], variables, tablero[0][-1], prefijo="Z"),
        "restricciones": [
            _ecuacion(fila[1:-1], variables, fila[-1]) for fila in tablero[1:]
        ],
        "variables": variables_por_tipo,
        "basicas": list(paso["filas"][1:]),
    }


def como_texto(paso: dict) -> str:
    """Forma estándar completa en texto plano."""
    estandar = describir(paso)
    lineas = [f"Fila Z: {estandar['objetivo']}", "Sujeto a:"]
    lineas += [f"  {restriccion}" for restriccion in estandar["restricciones"]]
    return "\n".join(lineas)
