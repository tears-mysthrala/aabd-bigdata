# ML 5072 · Aprendizaje no supervisado

Las tres tareas corresponden a la sección 11 del snapshot Moodle del 27 de noviembre de 2026. Los notebooks incluyen los resultados de su ejecución, las gráficas y las explicaciones. Los scripts reproducen los mismos cálculos.

| Tarea | Enunciado del snapshot | Python | Orange |
| --- | --- | --- | --- |
| [66252 · K-means](https://elearning20.hezkuntza.net/012053/mod/assign/view.php?id=66252) | [PDF](https://github.com/tears-mysthrala/aabd-bigdata/blob/ccda93df57d076b81d1a94b38c76242da046091a/materialak/Kmeans_Orange_Python.pdf) | [Notebook](kmeans.ipynb) · [script](kmeans.py) | [Flujo Iris](iris_kmeans.ows) |
| [66253 · PCA](https://elearning20.hezkuntza.net/012053/mod/assign/view.php?id=66253) | [PDF](https://github.com/tears-mysthrala/aabd-bigdata/blob/ccda93df57d076b81d1a94b38c76242da046091a/materialak/PCA_Orange_Python.pdf) | [Notebook](pca.ipynb) · [script](pca.py) | [Flujo Wine](wine_pca.ows) |
| [66270 · Segmentación](https://elearning20.hezkuntza.net/012053/mod/assign/view.php?id=66270) | [PDF](https://github.com/tears-mysthrala/aabd-bigdata/blob/ccda93df57d076b81d1a94b38c76242da046091a/materialak/PCA_Kmeans_Ariketa.pdf) | [Notebook](wholesale.ipynb) · [script](wholesale.py) | [Flujo Wholesale](wholesale_pca_kmeans.ows) |

Desde esta carpeta, ejecuta `uv sync --locked` y `uv run --locked jupyter lab`.
Para ejecutar un script con ventanas de gráficos, usa `uv run --locked python kmeans.py`
y sustituye el nombre por `pca.py` o `wholesale.py`. Para una comprobación sin ventanas,
usa `MPLBACKEND=agg`. Los análisis solo leen los datos locales o los incluidos en
scikit-learn, imprimen métricas y producen gráficos en memoria. Mantén `data/`
junto a los flujos de Orange. El widget File hace reproducible la entrada sin
depender del catálogo de Orange. Los tres flujos se reabrieron y ejecutaron con Orange 3.41.0. Iris usa la muestra de Orange, Wine la copia
del [catálogo de Orange](https://datasets.biolab.si/core/wine.tab) y Wholesale el CSV oficial.

## K-means · Iris y datos sintéticos

En Orange, **Select Columns** mueve iris a Metas. **Preprocess** estandariza las
cuatro medidas y la rama original omite ese paso. Cada k-Means prueba K=2…8 con
la normalización interna desactivada. Los dos Scatter Plot usan longitud y
anchura del pétalo y muestran, respectivamente, Cluster y especie. En la rama
normalizada los ejes son valores estandarizados.

Python obtiene 0,5818 con K=2 y 0,4599 con K=3 en el espacio estandarizado. Setosa
se separa de las otras dos especies, que se solapan. La frontera adicional de
K=3 reduce la separación media. Sin estandarizar, las medidas con mayor
dispersión tienen más influencia y K=2 obtiene 0,6810 en la nueva geometría.
Silhouette mide separación dentro de ese espacio y la especie solo sirve
para interpretar el resultado.

En los 300 puntos sintéticos, aumentar `cluster_std` de 0,8 a 2,5 baja la
Silhouette de K=4 de 0,8386 a 0,5323. Con 0,8, la inercia cae de 66,70
a 11,32 entre K=3 y K=4, y luego a 10,13 en K=5. Con 2,5 esas tres inercias
son 134,58, 87,64 y 77,93. El codo se difumina y el máximo de Silhouette
se mueve a K=3 (0,5805). El notebook muestra curvas y centroides.

## PCA · Wine

El flujo tiene un PCA con **Normalize variables** activo y otro con la opción
desactivada. El Scatter Plot usa **Transformed Data** y la clase Wine como color.
**Data Table** recibe **Components** para leer los coeficientes. Conserva dos
componentes en el gráfico y usa la curva acumulada para el umbral del 80 %.

Con la escala estándar, 5 componentes superan el 80 %, 8 alcanzan el 90 %
y `PCA(n_components=0.95)` selecciona 10 (96,17 %). PC1 explica el 36,20 %
y PC2 el 19,21 %. En el plano se distinguen las tres clases con cierto
solapamiento. Los tres mayores pesos absolutos de PC1 son Flavanoids (0,423),
Total phenols (0,395) y OD280/OD315 (0,376). El signo de un componente puede
invertirse. Sin normalizar, Proline tiene un peso absoluto de 0,9998 y PC1
concentra el 99,81 % de la varianza en unidades originales por el rango de
Proline.

## Segmentación · Wholesale Customers

El CSV contiene 440 clientes. Seis columnas de gasto entran en el modelo y
Channel y Region se conservan para interpretar los resultados. Los importes
son unidades monetarias anuales. Fuente y licencia CC BY 4.0 de Margarida
Cardoso. [UCI Wholesale Customers](https://archive.ics.uci.edu/dataset/292/wholesale+customers).
SHA-256 del CSV `c3d018c643565b85cee733c4a2ac76dd76e080e857cb23f0ccfcc2e15a6c17ef`.

- **PCA.** El camino Python aplica `log1p → StandardScaler → PCA(0.85) → KMeans`.
  Cuatro componentes explican el 92,07 %. La Silhouette sube de 0,2903 a 0,3158
  con K=2 y de 0,2594 a 0,2882 con K=3 al aplicar PCA sobre el mismo espacio
  estandarizado. La comparación mide compactación en espacios de distinta
  dimensión. K=2 maximiza el índice en la referencia Python.
- **Logaritmo.** A K=2, el ARI entre las particiones con y sin log es 0,131.
  En el gráfico sin log aparecen observaciones más alejadas y muchos clientes
  se comprimen en una zona. El log reduce la influencia de importes extremos.
  El aumento de Silhouette sin log a 0,5540 no basta para preferir esa variante
  porque también cambia la geometría de las distancias.
- **Perfiles Python.** En K=2, el grupo 0 tiene 188 clientes y mayor gasto en
  alimentación envasada y limpieza (Grocery 14.697 y Detergents_Paper 6.085).
  El grupo 1 tiene 252 clientes y mayor gasto en fresco y congelado (Fresh
  13.973 y Frozen 3.706), compatible con hostelería. Con K=3 aparecen un
  perfil de reposición (0), uno orientado a frescos (1) y compradores
  diversificados de gasto alto (2). Los números de cluster son arbitrarios.
- **Channel.** K=2 da 54 Horeca/134 Retail en el grupo 0 y 244 Horeca/8 Retail
  en el grupo 1. La pureza descriptiva es 85,91 % frente al 67,73 % que
  resultaría al asignar Horeca a todos. ARI = 0,514. La asignación por mayoría
  se obtiene sobre estas mismas filas y la pureza no estima precisión en
  clientes nuevos. K=3 da 79,77 % de pureza y ARI = 0,359.
- **Orange.** Se estandarizan los gastos y se mantienen 3 componentes
  (84,79 %). Los mayores pesos de PC1 corresponden a Grocery, Detergents_Paper
  y Milk. En PC2 destacan Frozen, Fresh y Delicassen. k-Means evalúa K=2…6
  sin reescalar las PCs. Merge Data recupera los gastos originales mediante
  Instance id antes de Box Plot. Puedes cambiar de categoría en Variables
  y conservar Cluster en Subgroups. En la ejecución capturada, el grupo C2
  de 39 clientes presenta medianas de 24.773 en Grocery y 12.420 en
  Detergents_Paper. En C1, con 401 clientes, son 3.993 y 694. Es razonable
  describir C2 como un segmento de compras intensivas de alimentación y
  limpieza. Las diferencias de preprocesamiento hacen que esos segmentos
  y sus recuentos difieran del camino Python.

![Flujo ejecutado en Orange](wholesale_orange.png)

![Box Plot de Grocery por cluster](wholesale_orange_boxplot.png)
