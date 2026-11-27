# %% [markdown]
# # Segmentación de clientes · PCA y K-means
# [Enunciado Moodle 66270](https://elearning20.hezkuntza.net/012053/mod/assign/view.php?id=66270).
# [Wholesale Customers de UCI](https://archive.ics.uci.edu/dataset/292/wholesale+customers)
# contiene 440 clientes y seis categorías de gasto anual en unidades monetarias.
# Channel y Region quedan fuera del ajuste. Channel se usa para contrastar el
# resultado al final. El CSV local conserva los bytes originales de UCI.

# %%
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler

root = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
data = pd.read_csv(root / "data" / "wholesale_customers.csv")
features = ["Fresh", "Milk", "Grocery", "Frozen", "Detergents_Paper", "Delicassen"]
spending = data[features]
assert data.shape == (440, 8)
assert spending.notna().all().all() and spending.ge(0).all().all()
assert data.Channel.value_counts().to_dict() == {1: 298, 2: 142}
assert set(data.Region) == {1, 2, 3}

# %% [markdown]
# ## Comparación controlada
# La referencia Python aplica log1p, estandarización y PCA al 85 %. El logaritmo
# atenúa las colas derechas sin eliminar clientes. Para medir su efecto se quita
# solo log1p y se conserva el umbral PCA. La referencia Orange estandariza sin
# logaritmo y usa un umbral PCA del 80 %. En ambos casos, los espacios que entran
# en K-means quedan determinados por los datos.


# %%
def preprocessing(use_log, variance):
    return Pipeline(
        [
            ("log", FunctionTransformer(np.log1p) if use_log else "passthrough"),
            ("scale", StandardScaler()),
            (
                "pca",
                PCA(n_components=variance, svd_solver="full")
                if variance
                else "passthrough",
            ),
        ]
    )


variants = {
    "Python": (True, 0.85),
    "Sin PCA": (True, None),
    "Sin log": (False, 0.85),
    "Referencia Orange": (False, 0.80),
}
spaces = {}
scores = {}
k_values = range(2, 7)
for name, (use_log, variance) in variants.items():
    transform = preprocessing(use_log, variance)
    coordinates = transform.fit_transform(spending)
    spaces[name] = coordinates
    pca = transform["pca"]
    if variance:
        retained = pca.explained_variance_ratio_.sum()
        assert retained >= variance
        weights = pd.DataFrame(
            pca.components_[:2].T, index=features, columns=["PC1", "PC2"]
        )
        print(f"\n{name}: {pca.n_components_} componentes, {retained:.2%} de varianza")
        for pc in weights:
            print(pc, weights[pc].abs().nlargest(3).round(3).to_dict())
    scores[name] = {}
    for k in k_values:
        model = KMeans(n_clusters=k, n_init=10, random_state=42).fit(coordinates)
        scores[name][k] = silhouette_score(coordinates, model.labels_)

comparison = pd.DataFrame(scores)
print("\nSilhouette por espacio y K:\n", comparison.round(4).to_string())
chosen_k = int(comparison["Python"].idxmax())
print(f"Mayor Silhouette en Python: K={chosen_k}")
print(
    "Delta PCA a K fijo:",
    (comparison["Python"] - comparison["Sin PCA"]).round(4).to_dict(),
)

# %% [markdown]
# ## Modelo final y efecto de quitar el logaritmo
# Se usa el máximo de Silhouette como criterio del modelo final. Se añade K=3,
# el ejemplo del PDF, para examinar si aporta un perfil comercial adicional.
# Comparar ambos gráficos con el mismo K aísla el cambio de preprocesamiento.
# Comparar Silhouette entre espacios describe la geometría de cada espacio.

# %%
final_model = Pipeline(
    [
        ("preprocess", preprocessing(True, 0.85)),
        ("clusters", KMeans(n_clusters=chosen_k, n_init=10, random_state=42)),
    ]
)
labels = final_model.fit_predict(spending)
np.testing.assert_allclose(
    final_model["preprocess"].transform(spending), spaces["Python"]
)
assert np.unique(labels).size == chosen_k

fig, axes = plt.subplots(1, 2, figsize=(11, 5), layout="constrained")
raw_labels = KMeans(n_clusters=chosen_k, n_init=10, random_state=42).fit_predict(
    spaces["Sin log"]
)
assert raw_labels.shape == labels.shape
for ax, name, groups in zip(
    axes, ("Python", "Sin log"), (labels, raw_labels), strict=True
):
    ax.scatter(*spaces[name][:, :2].T, c=groups, cmap="viridis", s=15, alpha=0.7)
    ax.set(title=f"{name} · K={chosen_k}", xlabel="PC1", ylabel="PC2")
print(
    f"Coincidencia de particiones con/sin log, ARI={adjusted_rand_score(labels, raw_labels):.3f}"
)
plt.show()

# %% [markdown]
# ## Perfiles y Channel
# Los perfiles se calculan con importes originales. La tabla de contingencia
# da los recuentos por canal. ARI mide concordancia sin asignar significado
# a los números de los clusters. La pureza asigna a cada grupo su canal
# mayoritario usando toda la muestra. Se compara con predecir siempre Horeca.


# %%
def describe(groups, title):
    profiled = data.assign(Cluster=groups)
    means = profiled.groupby("Cluster")[features].mean()
    counts = pd.crosstab(profiled.Cluster, profiled.Channel).rename(
        columns={1: "Horeca", 2: "Retail"}
    )
    assert counts.to_numpy().sum() == len(data)
    print(f"\n{title}\nGastos medios:\n{means.round().to_string()}")
    print(f"Canal:\n{counts.to_string()}")
    print(f"Pureza observada: {counts.max(axis=1).sum() / len(data):.2%}")
    print(f"Referencia Horeca: {(profiled.Channel == 1).mean():.2%}")
    print(f"ARI con Channel: {adjusted_rand_score(profiled.Channel, groups):.3f}")


describe(labels, f"Modelo final K={chosen_k}")
example = KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(spaces["Python"])
describe(example, "Comparación comercial K=3")

fig, axes = plt.subplots(2, 3, figsize=(12, 7), layout="constrained")
for ax, feature in zip(axes.flat, features, strict=True):
    ax.boxplot([data.loc[labels == group, feature] for group in range(chosen_k)])
    ax.set(title=feature, xlabel="Cluster", ylabel="Gasto anual")
    ax.set_xticks(range(1, chosen_k + 1), labels=range(chosen_k))
plt.show()
