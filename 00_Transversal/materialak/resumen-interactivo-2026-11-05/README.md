# Curso interactivo de Programación 5073

Abre `curso-programacion.html` en el navegador. Es la versión ampliada; conserva
el primer resumen en `preview.html` y `repaso-programacion.html`.

Incluye nueve lecciones, treinta preguntas con cuatro opciones, modos estudio y
examen, corrección y repaso por bloques, y la práctica de refrigeración del
simulacro A. Descarga desde la propia página el CSV, la plantilla Jupyter y la
solución en notebook o Python. Coloca CSV y notebook en la misma carpeta y usa
un entorno ya preparado con Pandas, NumPy, Scikit-Learn y Pydantic 2. El navegador
no ejecuta el código Python ni corrige las notas de práctica.

El formato 3 + 7 procede de la guía docente. Preguntas, dataset, tiempos y rúbrica
proceden del simulacro propio; no son el examen oficial. No se calcula una nota
penalizada porque la guía no cuantifica la penalización. La autoevaluación de
práctica es declarativa, no corrección automática. La solución escribe en una
carpeta de resultados nueva en cada ejecución.

Las respuestas y notas se guardan localmente si el navegador lo permite. Hay
descargas para conservar notas y resultados. No se realizan peticiones de red.
Los enlaces a las fuentes requieren conservar la ubicación dentro del repositorio;
las descargas y el contenido del curso están incluidos en el HTML.

## Regeneración

Desde la raíz del repositorio, con `markdown_it` disponible en el intérprete:

```bash
python 00_Transversal/materialak/resumen-interactivo-2026-11-05/build_course.py
```

`curso-ampliado.json` contiene las lecciones nuevas. `curso-template.html` contiene
la interfaz. El generador incorpora preguntas, claves, práctica y CSV desde las
fuentes canónicas, sin modificarlas. `manifest-curso.json` fija sus SHA-256.

## Verificación local del 5 de noviembre de 2026

- Ruff check y format check del generador pasan.
- Plantilla y solución cumplen el formato Jupyter. Solución ejecutada de principio
  a fin en el entorno existente de `09_Mock_Azterketa_64153`, con el CSV incluido
  y salidas aisladas. Pasan sus comprobaciones de limpieza, separación y entradas
  Pydantic: 308 filas válidas, 231 train y 77 test.
- En esa ejecución sintética: accuracy 0.9610, recall 1.0, precision 0.7273 y
  F1 0.8421. Baseline siempre-cero: accuracy 0.8961 y recall 0. Estas cifras no
  demuestran rendimiento industrial ni generalización real.
- Chromium/Playwright sin conexión: treinta preguntas y cuatro opciones,
  soluciones correctas, intento de 28 aciertos/1 error/1 blanco, bloqueo al
  entregar, modo estudio, persistencia tras recarga, cinco descargas, suma de
  rúbrica 7, enlaces existentes y nueve lecciones.
- Las cuatro vistas y las nueve lecciones caben a 1280 y 360 píxeles, sin
  desbordamiento horizontal ni errores JavaScript. Captura: `verificacion-curso.png`.
- Se envió el archivo ampliado a Zen. Las interacciones se comprobaron en
  Chromium; no se ha automatizado la aceptación visual de la persona en Zen.
