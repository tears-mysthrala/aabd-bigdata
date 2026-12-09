"""Build the offline study course from canonical local teaching material.

Run with the repository's existing exercise environment. Does not execute the
practice, change source material, open services or access the network.
"""

import hashlib
import json
import re
from pathlib import Path

from markdown_it import MarkdownIt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SUBJECT = ROOT / "04_Programazioa_5073"
EXAM = SUBJECT / "materialak/Mock_Exams_2026-10/EXAMEN_A.md"
SOLUTION = SUBJECT / "soluzioak/Mock_Exams_2026-10/SOLUCIONES_A.md"
CSV = SUBJECT / "data/mock_exams_2026_10/refrigeracion.csv"
GUIDE = SUBJECT / "materialak/Moodle_page_64153.md"
md = MarkdownIt("commonmark", {"html": False})
content = json.loads((HERE / "curso-ampliado.json").read_text())
exam = EXAM.read_text()
solution = SOLUTION.read_text()
keys = {}
for number, letter, reason in re.findall(
    r"^\| (\d+) \| ([ABCD]) \| (.+?) \|$", solution, re.MULTILINE
):
    keys[int(number)] = (ord(letter) - ord("A"), reason)

questions = []
for number, question, block in re.findall(
    r"\*\*(\d+)\. (.*?)\*\*\n(.*?)(?=\n\*\*\d+\.|\n## Parte práctica)",
    exam,
    re.DOTALL,
):
    options = re.findall(r"^- [ABCD]\) (.*)$", block, re.MULTILINE)
    answer, reason = keys[int(number)]
    assert len(options) == 4
    questions.append(
        {
            "id": int(number),
            "text": question,
            "options": options,
            "answer": answer,
            "reason": reason,
        }
    )
assert len(questions) == 30
assert [q["id"] for q in questions] == list(range(1, 31))

practice = exam.split("## Parte práctica", 1)[1]
intro, *parts = re.split(r"\n### P[1-4]\. ", practice)
assert len(parts) == 4
# Relative links from the canonical exam differ from the generated course.
intro = re.sub(
    r"\[CSV sintético\]\([^)]*\)", "CSV sintético descargable en esta página", intro
)
practice_sections = [md.render(part) for part in parts]
solution_code = re.findall(r"```python\n(.*?)```", solution, re.DOTALL)[0]
solution_code = solution_code.replace(
    'Path("04_Programazioa_5073/data/mock_exams_2026_10/refrigeracion.csv")',
    'Path("refrigeracion.csv")',
).replace(
    'out = Path("resultados_mock_programacion")\nout.mkdir(exist_ok=True)',
    "from datetime import datetime\n\n"
    'out = Path("resultados") / datetime.now().strftime("%Y%m%d-%H%M%S-%f")\n'
    "out.mkdir(parents=True, exist_ok=False)",
)


def markdown_cell(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(True)}


def code_cell(text):
    return {
        "cell_type": "code",
        "metadata": {},
        "execution_count": None,
        "outputs": [],
        "source": text.splitlines(True),
    }


def notebook(cells):
    for index, cell in enumerate(cells):
        cell["id"] = f"cell-{index:03d}"
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


title = (
    "# Práctica de Programación · cámaras frigoríficas\n\n"
    "Simulacro propio, no examen oficial. Datos sintéticos, anomalía actual.\n"
    "Guarda refrigeracion.csv junto a este notebook y usa un kernel con Pandas, "
    "NumPy, Scikit-Learn y Pydantic 2 ya preparados.\n"
    "Trabaja desde esta carpeta. No se necesitan Internet ni servicios.\n"
    "La solución crea una carpeta nueva en resultados/ en cada ejecución.\n"
    "No basta con ejecutar: explica decisiones, métricas y límites.\n"
)
starter_cells = [markdown_cell(title)]
for i, part in enumerate(parts, 1):
    starter_cells.extend(
        [
            markdown_cell(f"## P{i}. {part}"),
            code_cell(f"# P{i}: escribe tu solución aquí.\n"),
            markdown_cell(
                "### Justificación e interpretación\n\nEscribe aquí tu razonamiento."
            ),
        ]
    )
solution_cells = [markdown_cell(title)]
markers = ["source =", "train =", "metrics =", "class Solicitud"]
chunks = []
remaining = solution_code
for marker in markers:
    start, remaining = remaining.split(marker, 1)
    chunks.append(start)
    remaining = marker + remaining
    if marker != markers[-1]:
        # Advance past the current marker before searching for the next one.
        continue
chunks.append(remaining)
explanations = [
    "## Importaciones\nEl entorno debe estar preparado antes del simulacro.",
    "## P1 · Inspección y limpieza\nReglas fijas del caso; registra descartes con motivo. No imputes target.",
    "## P2 · Split y pipeline\nC04 queda fuera de entrenamiento. Los IDs no son features. El scaler se ajusta dentro del pipeline en train.",
    "## P3 · Métricas\nCompara con siempre-cero. Explica FP, FN y support; no selecciones el umbral mirando test.",
    "## P4 · Contrato de entrada\nComprueba rangos, finitud, extremos y entradas inválidas. Mantén el orden y la identidad de la clase positiva.",
]
for description, chunk in zip(explanations, chunks, strict=True):
    solution_cells.extend([markdown_cell(description), code_cell(chunk)])
rubric = solution.split("### P1 —", 1)[1]
solution_cells.append(
    markdown_cell("## Interpretación y rúbrica propuesta\n\n### P1 —" + rubric)
)

payload = {
    "lessons": content["lessons"],
    "questions": questions,
    "practiceIntro": md.render("## Práctica" + intro),
    "practiceSections": practice_sections,
    "hints": content["practical_hints"],
    "solutionCode": solution_code,
    "rubric": md.render("### P1 —" + rubric),
    "csv": CSV.read_text(),
    "starterNotebook": notebook(starter_cells),
    "solutionNotebook": notebook(solution_cells),
    "sources": {
        str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in [EXAM, SOLUTION, CSV, GUIDE]
    },
}
serialized = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
template = (HERE / "curso-template.html").read_text()
assert template.count("__COURSE_DATA__") == 1
(HERE / "curso-programacion.html").write_text(
    template.replace("__COURSE_DATA__", serialized)
)
(HERE / "manifest-curso.json").write_text(
    json.dumps({"sources": payload["sources"], "questions": len(questions)}, indent=2)
    + "\n"
)
print(
    f"Curso generado: {len(content['lessons'])} lecciones, {len(questions)} preguntas, 4 apartados prácticos."
)
