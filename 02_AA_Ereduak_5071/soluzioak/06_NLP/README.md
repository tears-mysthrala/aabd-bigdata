# NLP 5071 · Tokenización

La práctica 1.1 compara dos frases, tres pares de traducciones y el coste
hipotético de procesar mensajes. [Notebook docente de referencia](https://github.com/tears-mysthrala/aabd-bigdata/blob/ccda93df57d076b81d1a94b38c76242da046091a/00_Transversal/azterketak/1.1_tokenizazioa_euskara_ingelesa_soluzioa.ipynb).

- [Notebook ejecutado](tokenizazioa.ipynb).
- [Script equivalente](tokenizazioa.py). Desde esta carpeta, usa
  `uv sync --locked` y `uv run --locked python tokenizazioa.py`.
  Tiktoken descarga el vocabulario público de cl100k_base si falta en cache.
  Las frases se codifican localmente.

Con cl100k_base y tiktoken 0.14.0, las dos primeras frases tienen
**25 y 22 tokens**. Los comentarios con cifras orientativas del notebook
docente se quedan por debajo de los valores medidos. El script reconstruye
los textos a partir de los bytes, lo que permite inspeccionar piezas
individuales aunque corten un carácter UTF-8.

Los tres pares elegidos dan 6/4, 10/6 y 13/7. La diferencia depende del
vocabulario y de las expresiones seleccionadas. Con 27/16 tokens por
mensaje, 10.000 mensajes al día y el precio hipotético del enunciado,
el coste de entrada es 1,35/0,80 USD al día, con una diferencia anual
de 200,75 USD.
