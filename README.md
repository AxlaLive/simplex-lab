# Simplex Lab

Aplicación educativa para resolver problemas de programación lineal con el
método de la Gran M, implementado por el equipo sin librerías de optimización
externas, y revisar el procedimiento completo: solución, iteraciones del
método, gráfico para dos variables y análisis de sensibilidad.

Proyecto de Programación Lineal · Python + Streamlit

## Estado del proyecto

| Componente | Estado |
| --- | --- |
| Motor Gran M con aritmética exacta | Implementado |
| Conversión a forma estándar | Implementado |
| Interfaz conectada al motor | Implementado |
| Paso a paso con tableros reales y pivote resaltado | Implementado |
| Método gráfico para dos variables | Implementado |
| Análisis de sensibilidad | Implementado |
| Detección de infactibilidad y no acotación | Implementado |
| Detección de óptimos múltiples | Parcial |
| Detección de degeneración | Pendiente |

Dos aclaraciones sobre los estados parciales:

- **Óptimos múltiples:** la pestaña Sensibilidad informa que existe más de un
  punto óptimo, pero el estado que devuelve el motor todavía no lo distingue y
  la pestaña Solución lo presenta como un óptimo simple.
- **Degeneración:** el método llega a la solución correcta y las holguras
  muestran las restricciones activas, pero el estado no se informa como
  degenerado.

## Tecnologías

- Python 3.12
- Streamlit, interfaz
- pandas, tablas
- numpy y matplotlib, gráfico
- `fractions.Fraction`, aritmética exacta sin errores de redondeo

## Requisitos

- Python 3.12
- pip

## Instalación

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Ejecución

```bash
streamlit run app.py
```

La aplicación queda disponible en `http://localhost:8501`.

## Funcionalidades

### Entrada

- Maximización o minimización.
- Entre 1 y 10 variables de decisión.
- Restricciones con signo `≤`, `≥` o `=`, que se pueden agregar y quitar desde
  la tabla.
- Coeficientes enteros, decimales o fracciones, por ejemplo `2/5`.
- Siete problemas precargados que cubren los casos del taller.

### Salida

La zona de resultados tiene cuatro pestañas:

- **Solución:** estado del problema, valor óptimo de Z, valores de las variables
  y holgura de cada restricción.
- **Paso a paso:** un tablero por iteración, con la variable que entra, las
  razones, la variable que sale, el pivote resaltado y la explicación de la
  operación. Requiere elegir el modo Paso a paso antes de resolver.
- **Gráfico:** región factible, restricciones, vértices y recta de isoutilidad.
  Solo aplica con dos variables; se informa cuando no corresponde.
- **Sensibilidad:** precios sombra, costos reducidos y rangos de variación del
  lado derecho y de los coeficientes de la función objetivo. Solo está
  disponible cuando la solución es óptima; en otro caso explica el motivo.

## Convenciones del método

- Todos los coeficientes se manejan como fracciones exactas con
  `fractions.Fraction`.
- La constante M se representa de forma simbólica: cada valor se guarda como
  parte ordinaria más un coeficiente de M. No se reemplaza por un número
  arbitrariamente grande.
- Las restricciones con lado derecho negativo se multiplican por -1 y se
  invierte el sentido de la desigualdad. Una igualdad conserva su operador.
- Los problemas de minimización se resuelven negando los coeficientes de la
  función objetivo; el signo se restituye en el valor final de Z.
- Los signos de las restricciones se ingresan con los símbolos `≤`, `≥` e `=` y
  se normalizan en un solo lugar.

## Estructura del repositorio

```
simplex-lab/
├── app.py                      # Punto de entrada: entradas, validación y pestañas
├── motor/
│   ├── __init__.py
│   ├── forma_estandar.py       # Forma estándar y manejo de signos
│   ├── gran_m.py               # Método Gran M: base, pivoteo e iteraciones
│   └── sensibilidad.py         # Precios sombra, costos reducidos y rangos
├── visualizacion/
│   ├── __init__.py
│   ├── grafico.py              # Método gráfico: vértices, región e isoutilidad
│   └── tableros.py             # Representación de tableros y pivote
├── tests/
│   ├── fixtures.py
│   ├── test_gran_m.py
│   ├── test_grafico.py
│   └── test_tableros.py
├── docs/
│   └── mockup_SimplexLab.html  # Prototipo visual de referencia
├── .streamlit/
│   └── config.toml             # Tema y configuración de Streamlit
├── requirements.txt
└── .gitignore
```

## Comunicación entre la interfaz y el motor

La interfaz llama al motor y recibe datos. El motor no importa Streamlit, y el
módulo gráfico no reemplaza al método Simplex.

**Entrada del motor**

```python
{
    "sense": "Maximizar",            # o "Minimizar"
    "c": ["50", "80"],               # coeficientes de Z
    "A": [["2", "1"], ["1", "3"]],   # coeficientes por restricción
    "s": ["≤", "≤"],                 # ≤, ≥ o =
    "b": ["100", "90"],              # lado derecho
    "n": 2,                          # cantidad de variables
}
```

**Salida del motor**

```python
{
    "estado": "optimo",              # optimo | infactible | no_acotado
    "x": [...],                      # valores de las variables originales
    "Z": ...,                        # valor objetivo con el signo correcto
    "holguras": {"s1": 0, "s2": 0, "s3": 24},
    "pasos": [
        {
            "iteracion": 0,
            "tablero": ...,          # matriz del tablero con encabezados
            "entra": "x2",
            "razones": ["s1: 100/1 = 100", "s2: 90/3 = 30"],
            "sale": "s2",
            "pivote": {"fila": ..., "columna": ...},
            "explicacion": "...",
        }
    ],
}
```

## Pruebas

```bash
python -m unittest tests.test_gran_m tests.test_grafico tests.test_tableros
```

Son 24 pruebas automatizadas sobre el motor, el método gráfico y la
representación de tableros. El módulo de sensibilidad se validó contra la
solución del motor y todavía no tiene pruebas automatizadas propias.

## Integrantes

| Integrante | Responsabilidad | GitHub |
| --- | --- | --- |
| Alexandra Garavito Vargas | Motor Gran M y forma estándar | [@AxlaLive](https://github.com/AxlaLive) |
| Maria Alejandra Ramirez Grajales | Interfaz Streamlit y método gráfico | [@MalejandraR](https://github.com/MalejandraR) |
| Santiago Acevedo Gonzalez | Sensibilidad, pruebas de aceptación y documentación | [@SantiAcevedo6](https://github.com/SantiAcevedo6) |
