# %% [markdown]
# # GenAI · 4.2 Pipeline API (2026-12-09)
#
# Helburua: hoteleko hamar iritzi fikziozko ingeles sailkatzea eta
# Transformers v5eko galdera-erantzun, laburpen eta irudi adibideak errepikatzea.
# Iturria: `5073_3_GenAI.pdf`, 4.2 atala (4–6. orrialdeak).
# Eredu bakoitzak berrikuspen finkoa du. Inferentzia CPUan egiten da.
# Lehen aldian modeloen fitxategiak Hugging Face Hub-etik deskargatzen dira.

# %%
import re
from collections import Counter
from pathlib import Path

from PIL import Image
from transformers import pipeline

SENTIMENT_MODEL = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
SENTIMENT_REVISION = "714eb0fa89d2f80546fda750413ed43d93601a13"
GENERATION_MODEL = "Qwen/Qwen2.5-0.5B-Instruct"
GENERATION_REVISION = "7ae557604adf67be50417f59c2c2f167def9a775"
IMAGE_MODEL = "google/vit-base-patch16-224"
IMAGE_REVISION = "3f49326eb077187dfe1c2a2bb15fbd74e6ab91e3"
IMAGE_URL = (
    "https://huggingface.co/datasets/huggingface/documentation-images/"
    "resolve/main/hub/parrots.png"
)

# Konfiantza baxurako atalase didaktikoa. Balidazio-datuak behar ditu
# erabilera erreal batean. Iritzi mistoak puntuaziotik aparte aztertzen dira.
REVIEW_THRESHOLD = 0.70
MIXED_REVIEWS = {9, 10}
REVIEWS = (
    "The room was spotless and we slept wonderfully.",
    "Breakfast was excellent and the staff made us feel welcome.",
    "The hotel was quiet and only a short walk from the station.",
    "The receptionist solved our problem immediately.",
    "There was no hot water and nobody came to fix it.",
    "The sheets were dirty and the room smelled awful.",
    "The air conditioner rattled loudly all night.",
    "The hotel lost our reservation and charged us twice.",
    "The room was lovely, but the street noise kept me awake.",
    "Breakfast was okay, and the rest of the stay was about what I expected.",
)


# %% [markdown]
# ## Sentimentua eta eskuzko berrikuspena
#
# POSITIVE/NEGATIVE ereduko klaseak dira. Score-a ereduak aukeratutako
# klaserako puntuaketa da. `0.55` balioa atalase azpitik dago eta eskuz
# berrikusiko genuke, iritzia irakurrita. Iritzi mistoek score altua ere
# izan dezakete. Hamarren gaineko emaitzak ez dira zehaztasunaren neurri bat.


# %%
def sentiment_demo():
    classifier = pipeline(
        "sentiment-analysis",
        model=SENTIMENT_MODEL,
        revision=SENTIMENT_REVISION,
        device=-1,
    )
    predictions = classifier(list(REVIEWS), truncation=True, batch_size=4)
    counts = Counter(prediction["label"] for prediction in predictions)
    assert 8 <= len(REVIEWS) <= 10
    assert sum(counts.values()) == len(REVIEWS)
    assert counts.keys() <= {"POSITIVE", "NEGATIVE"}

    print("Zk  Etiketa   Score    Berrikusi  Iritzia")
    for number, (review, prediction) in enumerate(
        zip(REVIEWS, predictions, strict=True), start=1
    ):
        score = prediction["score"]
        assert 0.5 <= score <= 1.0
        needs_review = score < REVIEW_THRESHOLD or number in MIXED_REVIEWS
        review_flag = "bai" if needs_review else "-"
        label = prediction["label"]
        print(f"{number:2}  {label}  {score:.4f}   {review_flag:9}  {review}")
    print(f"Guztira: {counts['POSITIVE']} positibo, {counts['NEGATIVE']} negatibo.")


# %% [markdown]
# ## Galdera-erantzuna eta laburpena
#
# Bietan `text-generation` eta chat mezuen formatua erabiltzen dira.
# Galdera-erantzuna sorkuntzazkoa da eta ezaugarri hori kontuan hartu behar
# da testuinguruarekiko fideltasuna eskuz egiaztatzean. Laburpeneko assertek
# oinarrizko hutsuneak detektatzen dituzte. Garrantzitsuena da ideia nagusia
# mantendu eta testuak sostengatzen ez duen baieztapenik ez gehitzea.


# %%
def generation_demo():
    generator = pipeline(
        "text-generation",
        model=GENERATION_MODEL,
        revision=GENERATION_REVISION,
        dtype="auto",
        model_kwargs={"disable_mmap": True},
        device=-1,
    )
    context = (
        "Scikit-learn is a Python machine learning library. "
        "It was created in 2007 by David Cournapeau."
    )
    text = (
        "Deep learning is a subset of machine learning that uses neural networks "
        "with many layers. These networks can learn complex patterns from large "
        "amounts of data. Applications include computer vision, such as recognizing "
        "objects in images, and natural language processing, such as classifying text."
    )

    answer = generator(
        [
            {"role": "system", "content": "Answer using only the supplied context."},
            {"role": "user", "content": f"{context}\nWhen was Scikit-learn created?"},
        ],
        max_new_tokens=20,
        return_full_text=False,
        do_sample=False,
    )[0]["generated_text"].strip()
    summary = generator(
        [
            {
                "role": "system",
                "content": "Summarize the main idea in one sentence using only the text.",
            },
            {"role": "user", "content": text},
        ],
        max_new_tokens=45,
        return_full_text=False,
        do_sample=False,
    )[0]["generated_text"].strip()

    assert re.search(r"\b2007\b", answer), answer
    assert 0 < len(summary.split()) < len(text.split()), summary
    print(f"Galdera-erantzuna: {answer}")
    print(f"Laburpena: {summary}")


# %% [markdown]
# ## Irudiaren sailkapena
#
# Loroen adibidearen ordez bestelako irudi batekin errepika daiteke CLIko aukerarekin.
# Pipelineak irudi osoarentzako etiketa probableenak itzultzen ditu.


# %%
def image_demo(image_path=None):
    if image_path is None:
        image = IMAGE_URL
    else:
        with Image.open(image_path) as source:
            image = source.convert("RGB")

    classifier = pipeline(
        "image-classification", model=IMAGE_MODEL, revision=IMAGE_REVISION, device=-1
    )
    predictions = classifier(image, top_k=3)
    assert len(predictions) == 3
    scores = [item["score"] for item in predictions]
    assert all(0 <= score <= 1 for score in scores)
    assert scores == sorted(scores, reverse=True)
    for item in predictions:
        print(f"{item['label']}: {item['score']:.4f}")


# %%
def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "block",
        choices=("all", "sentiment", "generation", "image"),
        nargs="?",
        default="all",
    )
    parser.add_argument("--image", type=Path, help="Local image for the vision example")
    args = parser.parse_args()
    if args.image is not None and args.block not in {"all", "image"}:
        parser.error("--image requires the all or image block")

    if args.block in {"all", "sentiment"}:
        sentiment_demo()
    if args.block in {"all", "generation"}:
        generation_demo()
    if args.block in {"all", "image"}:
        image_demo(args.image)


if __name__ == "__main__":
    main()
