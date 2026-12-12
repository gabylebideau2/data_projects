"""Évolution nationale et classement des départements."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # pas besoin d'écran : on enregistre les images directement
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(Path("data") / "delinquance_propre.csv", dtype={"Code_departement": str})
noms = pd.read_csv(Path("data") / "departements.csv", dtype=str)
df = df.merge(noms, left_on="Code_departement", right_on="code", how="left")
df["libelle"] = df["nom"].fillna("?") + " (" + df["Code_departement"] + ")"
Path("figures").mkdir(exist_ok=True)
Path("resultats").mkdir(exist_ok=True)
SOURCE = "Source : SSMSI, bases statistiques départementales (data.gouv.fr)"

# 1. Taux national pour 1 000 habitants (ou logements) par année
df["denominateur"] = df["insee_pop"].where(df["indicateur"] != "Cambriolages de logement", df["insee_log"])
national = df.groupby(["indicateur", "annee"])[["nombre", "denominateur"]].sum().reset_index()
national["taux_pour_mille"] = national["nombre"] / national["denominateur"] * 1000

premiere, derniere = national["annee"].min(), national["annee"].max()
tableau = national.pivot(index="indicateur", columns="annee", values="taux_pour_mille")[[premiere, derniere]]
tableau["evolution_%"] = ((tableau[derniere] / tableau[premiere] - 1) * 100).where(tableau[premiere] > 0)
tableau = tableau.sort_values("evolution_%", ascending=False).round(3)
tableau.to_csv(Path("resultats") / "evolution_nationale.csv")
print(f"Taux nationaux pour 1 000, {premiere} et {derniere} :")
print(tableau.to_string())

# 2. Graphique : évolution en base 100 de six indicateurs
choix = [
    "Cambriolages de logement",
    "Violences physiques intrafamiliales",
    "Violences sexuelles",
    "Escroqueries et fraudes aux moyens de paiement",
    "Vols violents sans arme",
    "Trafic de stupéfiants",
]
fig, ax = plt.subplots(figsize=(10, 6))
for indicateur in choix:
    serie = national[national["indicateur"] == indicateur].set_index("annee")["nombre"]
    ax.plot(serie.index, serie / serie.iloc[0] * 100, marker="o", label=indicateur)
ax.axhline(100, color="grey", linewidth=0.8, linestyle="--")
ax.set_title(f"Nombre de faits enregistrés en France, base 100 en {premiere}")
ax.set_ylabel(f"Indice (100 = {premiere})")
ax.legend(fontsize=8)
fig.text(0.01, 0.01, SOURCE, fontsize=7)
fig.tight_layout()
fig.savefig(Path("figures") / "evolution_nationale.png", dpi=150)

# 3. Graphique : les 15 départements aux taux de cambriolage les plus élevés
INDICATEUR = "Cambriolages de logement"
top = (
    df[(df["indicateur"] == INDICATEUR) & (df["annee"] == derniere)]
    .nlargest(15, "taux_pour_mille")
    .sort_values("taux_pour_mille")
)
fig, ax = plt.subplots(figsize=(8, 6))
ax.barh(top["libelle"], top["taux_pour_mille"])
ax.set_title(f"{INDICATEUR} :\nles 15 départements les plus touchés en {derniere}")
ax.set_xlabel("Pour 1 000 logements")
ax.set_ylabel("Département")
fig.text(0.01, 0.01, SOURCE, fontsize=7)
fig.tight_layout()
fig.savefig(Path("figures") / "top15_cambriolages.png", dpi=150)

print("\nGraphiques enregistrés dans le dossier figures/")
