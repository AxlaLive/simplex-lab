# Manual de usuario

## 1. Qué hace la aplicación

Simplex Lab resuelve problemas de programación lineal con el método de la Gran
M y muestra todo el procedimiento: la solución, la forma estándar, cada
iteración del método, el gráfico cuando hay dos variables y el análisis de
sensibilidad. El cálculo usa fracciones exactas, así que no aparecen errores de
redondeo ni decimales en el paso a paso.

## 2. Requisitos y ejecución

Se necesita Python 3.12 y pip.

```bash
python3 -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

La aplicación se abre en `http://localhost:8501`.

## 3. La pantalla

![Pantalla principal con un problema cargado](capturas/01_panel.png)

A la izquierda está la entrada del problema: el objetivo (maximizar o
minimizar), la cantidad de variables, la función objetivo, las restricciones y
el modo de trabajo. Las restricciones se editan en una tabla donde se pueden
agregar y quitar filas. El botón **Resolver** calcula el problema.

A la derecha aparecen cuatro pestañas:

- **Solución:** estado, valor de Z, valores de las variables y holguras.
- **Paso a paso:** forma estándar y una iteración por tablero.
- **Gráfico:** región factible, vértices y recta de isoutilidad.
- **Sensibilidad:** precios sombra, costos reducidos y rangos.

Los coeficientes aceptan enteros, decimales y fracciones como `2/5`. En la
lista **Cargar un ejemplo** vienen siete problemas precargados.

## 4. Problema 1: maximización con dos variables

Se quiere maximizar la ganancia de dos productos.

```
Maximizar  Z = 50x1 + 80x2
Sujeto a   2x1 +  x2 ≤ 100
             x1 + 3x2 ≤ 90
                  x2 ≤ 40
```

**Cómo resolverlo.** Se elige el ejemplo "Región con restricción redundante",
se selecciona el modo **Paso a paso** y se pulsa **Resolver**.

![Solución del problema 1](capturas/02_problema1_solucion.png)

La solución óptima es **Z = 3380**, con **x1 = 42** y **x2 = 16**. La tabla de
restricciones muestra que la primera y la segunda quedan activas, con holgura
cero, mientras que la tercera tiene una holgura de 24: sobra capacidad.

En la pestaña **Paso a paso** aparece primero la forma estándar del problema y
después cada iteración con el tablero, la variable que entra, las razones, la
variable que sale y el pivote resaltado. Este problema necesita dos
iteraciones.

![Forma estándar e iteraciones del problema 1](capturas/03_problema1_paso_a_paso.png)

La forma estándar agrega una holgura por cada restricción:

```
Fila Z: Z - 50x1 - 80x2 = 0
  2x1 +  x2 + s1        = 100
    x1 + 3x2      + s2   = 90
         x2            + s3 = 40
```

La pestaña **Gráfico** dibuja la región factible, rotula cada restricción y
marca los vértices con sus coordenadas y su valor de Z. La recta punteada es la
curva de nivel del objetivo en el óptimo.

![Gráfico del problema 1](capturas/04_problema1_grafico.png)

## 5. Problema 2: minimización con igualdad, mayor o igual y lado derecho negativo

```
Minimizar  Z = 4x1 + x2
Sujeto a   3x1 +  x2 = 3
           4x1 + 3x2 ≥ 6
           -x1 - 2x2 ≥ -4
```

**Cómo resolverlo.** Se elige el ejemplo "Minimizar con =, ≥ y lado derecho
negativo" y se resuelve.

![Solución del problema 2](capturas/05_problema2_solucion.png)

El óptimo es **Z = 17/5**, con **x1 = 2/5** y **x2 = 9/5**. La tercera
restricción tiene el lado derecho negativo: la aplicación la multiplica por -1,
invierte el signo de la desigualdad y trabaja con `x1 + 2x2 ≤ 4`.

La forma estándar de este problema es la que muestra los tres tipos de variable
que agrega el método:

![Forma estándar con excesos y artificiales](capturas/06_problema2_estandar.png)

```
Fila Z: Z + (4-7M)x1 + (1-4M)x2 + M e1 = -9M
  3x1 + x2 + a1        = 3
  4x1 + 3x2      - e1 + a2 = 6
   x1 + 2x2 + s1          = 4
```

Las variables `a1` y `a2` son artificiales, la `e1` es un exceso y la `s1` es la
holgura de la restricción que cambió de signo. La penalización M aparece en la
fila Z y las artificiales arrancan como variables básicas.

## 6. Análisis de sensibilidad

Para el problema 1 la pestaña muestra:

- Precio sombra de la restricción 1: 14. Cada unidad adicional de capacidad
  aumenta Z en 14, mientras el lado derecho se mantenga entre 30 y 180.
- Precio sombra de la restricción 2: 22, con el lado derecho entre 50 y 150.
- Precio sombra de la restricción 3: 0. Tiene holgura, así que aumentarla no
  cambia el resultado.
- Rangos de los coeficientes del objetivo: x1 entre 80/3 y 160, x2 entre 25 y
  150.

Cuando el problema no es óptimo, la pestaña explica por qué el análisis no está
disponible.

## 7. Exportar el paso a paso

Cuando hay un resultado en pantalla, el botón **Exportar PDF** del panel derecho
abre una vista previa del informe. La descarga se hace desde esa misma ventana.

El documento reúne el enunciado, la solución, el gráfico y el paso a paso con
sus tableros, organizados en páginas. El archivo se llama
`simplex-lab-informe.pdf`.

## 8. Casos especiales

| Ejemplo precargado | Qué muestra |
| --- | --- |
| Infactible | Las restricciones se contradicen y no hay solución |
| No acotado | Z puede crecer sin límite |
| Óptimos múltiples | Más de un punto da el mismo Z óptimo |
| Degenerado | Una variable básica vale cero en el tablero final |

## 9. Limitaciones

- El gráfico solo se dibuja con dos variables. Con más variables la pestaña lo
  informa.
- La cantidad de variables va de 1 a 10.
- El análisis de sensibilidad requiere una solución óptima.
