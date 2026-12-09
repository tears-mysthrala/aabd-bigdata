# %% [markdown]
# # PCA · Wine
# [Enunciado Moodle 66253](https://elearning20.hezkuntza.net/012053/mod/assign/view.php?id=66253).
# Wine tiene 178 vinos y 13 medidas químicas. PCA recibe las medidas y las clases
# se usan para colorear los gráficos. Se estandarizan las columnas para que el
# rango numérico de una medida no domine la covarianza.

# %%
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

wine = load_wine()
scaled = StandardScaler().fit_transform(wine.data)
full_model = PCA(svd_solver="full").fit(scaled)
cumulative = full_model.explained_variance_ratio_.cumsum()
count_80 = int(np.searchsorted(cumulative, 0.80, side="right") + 1)
count_90 = int(np.searchsorted(cumulative, 0.90, side="left") + 1)
model_95 = PCA(n_components=0.95, svd_solver="full").fit(scaled)
assert wine.data.shape == (178, 13)
assert cumulative[count_80 - 2] <= 0.80 < cumulative[count_80 - 1]
assert (
    cumulative[model_95.n_components_ - 2]
    <= 0.95
    < cumulative[model_95.n_components_ - 1]
)
print(f"Más del 80 %: {count_80} componentes. Al menos 90 %: {count_90}.")
print(
    f"PCA(0.95): {model_95.n_components_}, con {model_95.explained_variance_ratio_.sum():.2%}."
)

fig, ax = plt.subplots(layout="constrained")
ax.plot(range(1, 14), 100 * cumulative, "o-")
for threshold in (80, 90, 95):
    ax.axhline(threshold, ls="--", lw=1, label=f"{threshold} %")
ax.set(xlabel="Componentes", ylabel="Varianza acumulada (%)", xticks=range(1, 14))
ax.legend()
plt.show()

# %% [markdown]
# ## Proyecciones y pesos
# El valor absoluto de cada coeficiente indica su peso dentro del componente.
# El signo de cada eje PCA es arbitrario. La correspondencia visual con las
# clases describe la proyección, sin medir capacidad de clasificación.

# %%
fig, axes = plt.subplots(1, 2, figsize=(11, 5), layout="constrained")
for ax, title, values in zip(
    axes, ("Estandarizada", "Sin escalar"), (scaled, wine.data), strict=True
):
    model = PCA(n_components=2, svd_solver="full")
    scores = model.fit_transform(values)
    weights = pd.DataFrame(
        model.components_.T, columns=["PC1", "PC2"], index=wine.feature_names
    )
    ranked = weights["PC1"].abs().nlargest(5)
    pc1, pc2 = model.explained_variance_ratio_
    assert scores.shape == (178, 2)
    assert weights.shape == (13, 2)
    print(f"{title}: PC1 {pc1:.2%}, PC2 {pc2:.2%}, retenida {pc1 + pc2:.2%}.")
    print(ranked.to_string())
    for label, name in enumerate(wine.target_names):
        ax.scatter(*scores[wine.target == label].T, label=name, alpha=0.8)
    ax.set(title=title, xlabel=f"PC1 ({pc1:.2%})", ylabel=f"PC2 ({pc2:.2%})")
    ax.legend()
plt.show()

# %% [markdown]
# La proyección estandarizada muestra tres grupos distinguibles, con cierto
# solapamiento en las fronteras. Sin escalar, Proline domina PC1 por su desviación
# estándar en unidades originales. La varianza explicada aparente aumenta en ese
# espacio dominado por Proline, aunque el resto de medidas queda peor representado.
