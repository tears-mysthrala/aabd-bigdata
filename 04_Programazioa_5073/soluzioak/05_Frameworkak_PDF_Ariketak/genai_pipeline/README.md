# GenAI · 4.2 Pipeline API

El [PDF de GenAI](https://github.com/tears-mysthrala/aabd-bigdata/blob/4b1710088797efad4461769091d2a200ba68b80b/materialak/5073_3_GenAI.pdf), páginas 4–6,
y el [cuaderno docente](https://github.com/tears-mysthrala/aabd-bigdata/blob/4b1710088797efad4461769091d2a200ba68b80b/materialak/3_Apunteetako_adibideak_URLa.ipynb)
corresponden al [snapshot Moodle del 9 de diciembre de 2026](https://github.com/tears-mysthrala/aabd-bigdata/tree/4b1710088797efad4461769091d2a200ba68b80b/materialak).
El ejercicio de las reseñas corresponde al §4.2 de esa edición. La revisión
actualiza las demostraciones de preguntas y resumen a `text-generation`.

- [Cuaderno de la práctica](genai_4_2.ipynb).
- [Script con las funciones y las diez reseñas](genai_4_2.py).
- [Entorno](pyproject.toml) y [dependencias resueltas](uv.lock), Python 3.13
  y PyTorch CPU.

Ejecuta estos comandos desde esta carpeta.

```bash
uv sync --locked --python 3.13
uv run --locked python genai_4_2.py
uv run --locked python genai_4_2.py sentiment
uv run --locked python genai_4_2.py image --image /ruta/a/una/imagen.png
```

En Jupyter, selecciona el Python de `.venv` como kernel y abre el cuaderno desde
esta carpeta para que pueda importar el script. La primera ejecución descarga
los modelos públicos de revisiones fijas en la caché de Hugging Face. Los pesos
ocupan alrededor de 1,6 GB en conjunto. La demostración de visión carga por
defecto la imagen pública de loros de la [ficha de ViT](https://huggingface.co/google/vit-base-patch16-224).
Con la caché preparada, se pueden ejecutar sin red los bloques de texto y
el de visión con `--image`, usando `HF_HUB_OFFLINE=1`. La inferencia se realiza
en CPU y las reseñas son ficticias.

El clasificador devuelve una etiqueta y un score por reseña. El recuento debe
cuadrar con las diez entradas. La revisión manual se aplica a scores por
debajo de 0,70 y a ejemplos de contenido mixto aunque su score sea alto.
El umbral es ilustrativo y el score carece de calibración para reseñas de
hotel. Una reseña de 0,55 requeriría leer el texto antes de decidir. Para uso
real harían falta etiquetas humanas y una evaluación con reseñas del dominio.

La pregunta se contrasta con el año explícito del contexto. La prueba de
resumen comprueba que la salida tenga contenido y sea más corta. Su fidelidad
se revisa leyendo la salida, ya que el assert mide longitud. ViT devuelve
tres etiquetas ordenadas por score para la imagen completa.

En la ejecución local del cuaderno se obtuvieron cinco etiquetas positivas
y cinco negativas. Qwen dio el año 2007 y conservó en el resumen la idea de
las redes multicapa y las aplicaciones en imagen y texto. ViT dio
`macaw` como primera clase (score 0,9905).

## 5.3 · Extraer JSON de un parte de mantenimiento

El [cuaderno](genai_5_3.ipynb) y el [script](genai_5_3.py) resuelven el
enunciado de la página 15 y las celdas docentes 24–25 (índices desde cero).
El parte del ejercicio describe 250 piezas producidas, 18 defectuosas
atribuibles al día y 232 buenas. El 7,20 % de defectos resulta de excluir las
dos piezas de ayer. La etiqueta esperada en este caso es `OHARRA`.

```bash
uv sync --locked --extra openrouter
uv run --locked --extra openrouter python genai_5_3.py --local-check
```

La prueba local usa una respuesta de ejemplo. Comprueba el paso del parte
por la cadena LangChain y rechaza Markdown, un cálculo erróneo, el porcentaje
como texto y claves duplicadas. La ejecución con el modelo remoto queda
pendiente de `OPENROUTER_API_KEY`.

```bash
uv run --locked --extra openrouter python genai_5_3.py \
  --openrouter nvidia/nemotron-3-ultra-550b-a55b:free
```

La opción envía únicamente el parte ficticio al modelo gratuito elegido. El
resultado pasa primero por `json.loads()` y luego se contrasta con los tipos
y valores calculados de forma determinista. `temperature=0` reduce el
muestreo y se mantiene la validación del resultado. El sufijo `:free`
depende de disponibilidad y cuota del proveedor.
