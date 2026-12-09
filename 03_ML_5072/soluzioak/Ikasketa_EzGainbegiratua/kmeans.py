# %% [markdown]
# # K-means · Iris y grupos sintéticos
# [Enunciado Moodle 66252](https://elearning20.hezkuntza.net/012053/mod/assign/view.php?id=66252).
# Iris tiene 150 filas y cuatro medidas en cm. La especie se reserva para colorear
# y comparar. Silhouette mide cohesión y separación en el espacio ajustado.
# La inercia mide distancias cuadráticas a los centroides y decrece al añadir grupos.

# %%
import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris, make_blobs
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

# %% [markdown]
# ## Iris · K de 2 a 8, con y sin normalización
# Se conserva la semilla y el número de reinicios. Los ejes de las gráficas
# muestran medidas originales para comparar las mismas flores.

# %%
iris = load_iris()
iris_scaled = StandardScaler().fit_transform(iris.data)
iris_range = range(2, 9)
iris_results = {}
for name, values in {"Estandarizada": iris_scaled, "Original": iris.data}.items():
    models = [
        KMeans(n_clusters=k, n_init=10, random_state=42).fit(values) for k in iris_range
    ]
    scores = [silhouette_score(values, model.labels_) for model in models]
    iris_results[name] = (scores, models)
    print(name, {k: round(s, 4) for k, s in zip(iris_range, scores, strict=True)})
assert iris.data.shape == (150, 4)
assert iris_results["Estandarizada"][0][0] > iris_results["Estandarizada"][0][1]

fig, axes = plt.subplots(2, 2, figsize=(10, 8), layout="constrained")
for ax, name in zip(axes.flat, iris_results, strict=False):
    scores, models = iris_results[name]
    best = int(np.argmax(scores))
    scatter = ax.scatter(iris.data[:, 2], iris.data[:, 3], c=models[best].labels_)
    ax.legend(*scatter.legend_elements(), title="Cluster")
    ax.set_title(f"{name}, K={iris_range[best]}")
ax = axes[1, 0]
scatter = ax.scatter(iris.data[:, 2], iris.data[:, 3], c=iris.target)
ax.legend(scatter.legend_elements()[0], iris.target_names, title="Especie")
ax.set_title("Especies de Iris")
ax = axes[1, 1]
model = iris_results["Estandarizada"][1][1]
scatter = ax.scatter(iris.data[:, 2], iris.data[:, 3], c=model.labels_)
ax.legend(*scatter.legend_elements(), title="Cluster")
ax.set_title("Estandarizada, K=3")
for ax in axes.flat:
    ax.set(xlabel="Longitud del pétalo (cm)", ylabel="Anchura del pétalo (cm)")
plt.show()

# %% [markdown]
# Setosa queda lejos de las otras dos especies. Versicolor y Virginica se acercan
# y se solapan. Dividirlas añade una frontera de menor separación y baja la
# Silhouette media. Sin escalar, las medidas con mayor dispersión, especialmente
# la longitud del pétalo, pesan más en la distancia. Los dos scores describen
# geometrías distintas, por lo que una subida no prueba una mejor clasificación.

# %% [markdown]
# ## Datos sintéticos · Ukondoaren metodoa
# Misma semilla, 300 observaciones, cuatro centros y ocho
# valores candidatos de K. La segunda ejecución aumenta solo la dispersión.

# %%
k_values = range(2, 10)
fig, axes = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
groups_fig, groups_axes = plt.subplots(1, 2, figsize=(11, 5), layout="constrained")
for std, ax in zip((0.8, 2.5), groups_axes, strict=True):
    x, _ = make_blobs(n_samples=300, centers=4, cluster_std=std, random_state=42)
    scaled = StandardScaler().fit_transform(x)
    models = [
        KMeans(n_clusters=k, n_init=10, random_state=42).fit(scaled) for k in k_values
    ]
    inertia = [model.inertia_ for model in models]
    silhouette = [silhouette_score(scaled, model.labels_) for model in models]
    assert np.all(np.diff(inertia) <= 1e-9)
    model = models[k_values.index(4)]
    assert model.cluster_centers_.shape == (4, 2)
    assert np.unique(model.labels_).size == 4
    print(f"std={std}  K      inercia   silhouette")
    for k, loss, score in zip(k_values, inertia, silhouette, strict=True):
        print(f"         {k}      {loss:7.2f}   {score:.4f}")
    axes[0].plot(k_values, inertia, "o-", label=f"std={std}")
    axes[1].plot(k_values, silhouette, "s-", label=f"std={std}")
    ax.scatter(*scaled.T, c=model.labels_, cmap="viridis")
    ax.scatter(
        *model.cluster_centers_.T, c="red", marker="X", s=130, label="Centroides"
    )
    ax.set(title=f"K=4, std={std}", xlabel="Variable 1 (z)", ylabel="Variable 2 (z)")
    ax.legend()
for ax, metric in zip(axes, ("Inercia", "Silhouette"), strict=True):
    ax.set(xlabel="K", ylabel=metric, xticks=list(k_values))
    ax.legend()
plt.show()

# %% [markdown]
# Con std=0,8 se recuperan cuatro nubes y la caída de inercia se reduce claramente
# al pasar de K=4 a K=5. Con std=2,5 las nubes se solapan, disminuye la Silhouette
# de K=4 y el codo pierde nitidez. Se conserva K=4 en ambos gráficos para visualizar
# el efecto manteniendo fijo el número de grupos.
