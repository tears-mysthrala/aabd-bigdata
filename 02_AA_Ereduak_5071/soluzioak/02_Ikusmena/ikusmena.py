# %% [markdown]
# # 5071 · Ikusmena
# Ariketen jatorria: 5071_02_Ikusmena.pptx, 6, 13–21, 24–27 eta 45. diapositibak.
# Lagin-irudiak eta digits datu-multzoa scikit-learn paketean daude.

# %%
import argparse
from pathlib import Path

import albumentations as A
import cv2
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_digits, load_sample_image
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.svm import SVC


def mosaic(title, items, columns=3):
    rows = (len(items) + columns - 1) // columns
    figure, axes = plt.subplots(
        rows, columns, squeeze=False, figsize=(3 * columns, 3 * rows)
    )
    for ax in axes.flat:
        ax.axis("off")
    for ax, (caption, image) in zip(axes.flat, items):
        ax.imshow(image, cmap="gray", vmin=0, vmax=255)
        ax.set_title(caption)
    figure.suptitle(title)
    figure.tight_layout()
    return figure


# %% [markdown]
# ## 1.1 · Pixelak eta kolore-espazioak
# OpenCVk BGR erabiltzen du, Matplotlibek RGB. Grisa kanal bakarrekoa da.
# HSVren H kanalak ñabardura adierazten du, OpenCVren uint8 formatuan 0–179.


# %%
def pixels(image_path=None):
    if image_path is None:
        rgb = load_sample_image("china.jpg")
        bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    else:
        bgr = cv2.imread(str(image_path))
        if bgr is None:
            raise ValueError(f"Irudia ezin izan da irakurri: {image_path}")
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)

    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    assert np.array_equal(rgb, bgr[..., ::-1])
    assert gray.shape == rgb.shape[:2] and hsv.shape == rgb.shape
    print(
        f"Forma: {rgb.shape}, pixelak: {gray.size}, balioak: {rgb.size}. "
        f"(0,0): RGB {rgb[0, 0]}, BGR {bgr[0, 0]}, gris {gray[0, 0]}, HSV {hsv[0, 0]}."
    )
    return mosaic(
        "Pixelak eta kolore-espazioak",
        [("RGB", rgb), ("Grisa", gray), ("HSV: H (0–179)", hsv[..., 0])],
    )


# %% [markdown]
# ## 1.2 · Aurreprozesamendua
# Letterboxek proportzioa mantentzen du. Normalizazioa kanal bakoitzean
# dago, RGB ordenan. Iragazkiak zaratarik gabeko erreferentziarekin neurtzen
# dira: MAE txikiagoak pixel-mailako hurbiltasun handiagoa esan nahi du.


# %%
def letterbox(rgb, size=(224, 224)):
    height, width = rgb.shape[:2]
    target_h, target_w = size
    scale = min(target_h / height, target_w / width)
    resized_w, resized_h = max(1, round(width * scale)), max(1, round(height * scale))
    resized = cv2.resize(rgb, (resized_w, resized_h), interpolation=cv2.INTER_AREA)
    canvas = np.full((target_h, target_w, 3), 114, dtype=rgb.dtype)
    top, left = (target_h - resized_h) // 2, (target_w - resized_w) // 2
    canvas[top : top + resized_h, left : left + resized_w] = resized
    return canvas


def preprocessing():
    rgb = load_sample_image("flower.jpg")
    stretched = cv2.resize(rgb, (224, 224))
    padded = letterbox(rgb)
    unit = padded.astype(np.float32) / 255
    mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
    std = np.array([0.229, 0.224, 0.225], dtype=np.float32)
    standardized = (unit - mean) / std

    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    dark = np.clip(gray * 0.4 + 30, 0, 255).astype(np.uint8)
    he = cv2.equalizeHist(dark)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(dark)
    rng = np.random.default_rng(42)
    noise = rng.random(gray.shape)
    noisy = np.where(noise < 0.025, 0, np.where(noise > 0.975, 255, gray)).astype(
        np.uint8
    )
    filtered = [
        ("Zaratatsua", noisy),
        ("Gaussian", cv2.GaussianBlur(noisy, (5, 5), 0)),
        ("Median", cv2.medianBlur(noisy, 5)),
        ("Bilateral", cv2.bilateralFilter(noisy, 9, 75, 75)),
    ]
    assert padded.shape == (224, 224, 3)
    assert standardized.dtype == np.float32
    assert np.allclose(standardized * std + mean, unit, atol=1e-6)
    errors = {
        label: float(np.abs(image.astype(np.float32) - gray).mean())
        for label, image in filtered
    }
    print(
        "ImageNet normalizazioa, kanalen batezbestekoak:",
        standardized.mean(axis=(0, 1)),
    )
    print(
        "Gatza-piperra zarata, MAE (pixel-balioak):",
        {k: round(v, 2) for k, v in errors.items()},
    )
    return (
        mosaic(
            "Tamaina",
            [("Jatorrizkoa", rgb), ("Resize", stretched), ("Letterbox", padded)],
        ),
        mosaic(
            "Kontrastea", [("Iluna", dark), ("HE globala", he), ("CLAHE lokala", clahe)]
        ),
        mosaic("Zarata kentzea (gatza-piperra)", filtered, columns=4),
    )


# %% [markdown]
# ## 1.3 · Augmentation
# Sei transformazio erreproduzigarri. Rotazio handiak eta crop-ak arriskutsuak
# dira etiketa orientazioaren edo objektuko xehetasun baten menpe dagoenean.


# %%
def augmentation():
    rgb = load_sample_image("flower.jpg")
    h, w = rgb.shape[:2]
    transforms = {
        "Flip horizontala": A.HorizontalFlip(p=1),
        "Rotazioa (15°)": A.Rotate(limit=(15, 15), p=1),
        "Distira/kontrastea": A.RandomBrightnessContrast(p=1),
        "Zarata gausstarra": A.GaussNoise(p=1),
        "Blur": A.Blur(blur_limit=(5, 5), p=1),
        "Crop zentrala": A.CenterCrop(height=h * 2 // 3, width=w * 2 // 3, p=1),
    }
    results = [
        (label, A.Compose([transform], seed=42)(image=rgb)["image"])
        for label, transform in transforms.items()
    ]
    assert len(results) == 6 and all(image.ndim == 3 for _, image in results)
    assert np.array_equal(results[0][1], rgb[:, ::-1])
    assert results[-1][1].shape[:2] == (h * 2 // 3, w * 2 // 3)
    rotations = [
        (
            f"{angle}°",
            A.Compose([A.Rotate(limit=(angle, angle), p=1)], seed=42)(image=rgb)[
                "image"
            ],
        )
        for angle in (5, 15, 45, 90, 135, 180)
    ]
    return mosaic("Sei transformazio", results), mosaic("Rotazio-mailak", rotations)


# %% [markdown]
# ## 5.2 · PCA + SVM eta azpitaldeak
# PCA train multzoan doitzen da. Demoak zenbakiak erabiltzen ditu eta testeko
# harrapaketa-baldintza biak alderatzen ditu, iluntze sintetikoarekin.
# LFWren neurketa egiteko, erabili soilik baimendutako datu eta etiketak.


# %%
def evaluate(features, labels, groups=None):
    train, test = train_test_split(
        np.arange(len(labels)), test_size=0.25, random_state=42, stratify=labels
    )
    model = make_pipeline(PCA(n_components=0.95), SVC(class_weight="balanced"))
    model.fit(features[train], labels[train])
    correct = model.predict(features[test]) == labels[test]
    print(f"Accuracy orokorra: {correct.mean():.3f} (n={len(test)})")

    if groups is None:
        # Lagin eta eredu berak, baldintzaren eragina modu parekatuan ikusteko.
        dark_correct = model.predict(features[test] * 0.35) == labels[test]
        for name, result in (("arrunta", correct), ("ilundua (%35)", dark_correct)):
            print(f"{name}: {len(result) - result.sum()}/{len(result)} errore")
    else:
        for group in np.unique(groups[test]):
            outcomes = correct[groups[test] == group]
            print(f"{group}: {len(outcomes) - outcomes.sum()}/{len(outcomes)} errore")
        if len(np.unique(groups[test])) < 2:
            print(
                "Test multzoan talde bakarra dago; ezin da taldeen arteko aldea neurtu."
            )
    return correct


def demo_audit():
    digits = load_digits()
    print("Digits demo metodologikoa (ez aurpegiak):")
    return evaluate(digits.data, digits.target)


def authorized_audit(path):
    with np.load(path, allow_pickle=False) as data:
        features, labels, groups = data["X"], data["y"], data["groups"]
    if (
        features.ndim != 2
        or labels.shape != (len(features),)
        or groups.shape != labels.shape
        or groups.dtype.kind not in "US"
        or not np.isfinite(features).all()
        or not np.all(np.char.str_len(np.char.strip(groups)) > 0)
    ):
        raise ValueError(
            "NPZ: X matrize numeriko finitua, y etiketak eta groups etiketak espero dira"
        )
    return evaluate(features, labels, groups)


# %%
def main():
    parser = argparse.ArgumentParser(description="5071 Ikusmena: ariketa lokalak")
    parser.add_argument("--image", type=Path, help="1.1 ariketako norberaren argazkia")
    parser.add_argument("--output", type=Path, help="PNG irteeren direktorioa")
    parser.add_argument(
        "--authorized-npz", type=Path, help="5.2rako baimendutako datuak eta taldeak"
    )
    args = parser.parse_args()
    figures = (pixels(args.image), *preprocessing(), *augmentation())
    demo_audit()
    if args.authorized_npz is not None:
        authorized_audit(args.authorized_npz)
    if args.output is not None:
        args.output.mkdir(parents=True, exist_ok=True)
        for i, figure in enumerate(figures, start=1):
            figure.savefig(args.output / f"ikusmena_{i}.png", dpi=130)
    plt.close("all")


if __name__ == "__main__":
    main()
