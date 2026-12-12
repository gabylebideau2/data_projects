"""Délinquance enregistrée et délinquance subie : comparaison avec l'enquête Cadre de vie et sécurité (CVS).

L'enquête CVS interroge chaque année un échantillon de ménages de France métropolitaine sur les atteintes
qu'ils ont subies, qu'ils les aient signalées ou non. Elle couvre les faits de 2006 à 2018 : la comparaison
avec la base SSMSI (2016-2025) ne porte donc que sur 2016-2018, et sur la métropole seulement.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

cvs = pd.read_csv(Path("data") / "victimation_cvs.csv", dtype={"PERIODE_REF": str})
ssmsi = pd.read_csv(Path("data") / "delinquance_propre.csv", dtype={"Code_departement": str})
Path("figures").mkdir(exist_ok=True)
Path("resultats").mkdir(exist_ok=True)
SOURCE = "Sources : SSMSI-Insee, enquêtes Cadre de vie et sécurité ; SSMSI, bases départementales (data.gouv.fr)"
BLEU = "#2370cd"

# 1. Taux de plainte : part des victimes qui ont porté plainte pour le dernier fait subi.
# L'enquête cumule plusieurs vagues pour avoir assez de victimes ; on prend la plus récente.
declaration = cvs[(cvs["VENTILATION"] == "Déclaration à la police ou à la gendarmerie")
                  & (cvs["MILLESIME"] == cvs["MILLESIME"].max())]
lignes = []
for atteinte, groupe in declaration.groupby("MODULE_ENQUETE"):
    victimes = groupe["VAL_DIFF"].sum()  # somme des modalités diffusées
    plaintes = groupe.loc[groupe["MODALITE"] == "Dépôt de plainte", "VAL_DIFF"].iloc[0]
    lignes.append({"atteinte": atteinte, "periode": groupe["PERIODE_REF"].iloc[0],
                   "victimes_par_an": victimes, "plaintes_par_an": plaintes,
                   "taux_de_plainte_%": plaintes / victimes * 100})
plainte = pd.DataFrame(lignes).sort_values("taux_de_plainte_%")
plainte.round(1).to_csv(Path("resultats") / "taux_de_plainte.csv", index=False)
print("Taux de plainte (dernier fait subi, France métropolitaine) :")
print(plainte[["atteinte", "periode", "taux_de_plainte_%"]].round(1).to_string(index=False))

fig, ax = plt.subplots(figsize=(10, 6))
etiquettes = plainte["atteinte"] + " (" + plainte["periode"] + ")"
barres = ax.barh(etiquettes, plainte["taux_de_plainte_%"], color=BLEU, height=0.6)
ax.bar_label(barres, labels=[f"{v:.0f} %" for v in plainte["taux_de_plainte_%"]], padding=4, fontsize=9)
ax.set_xlim(0, 100)
ax.set_xlabel("Part des victimes ayant porté plainte (%)")
ax.set_title("Combien de victimes portent plainte ?")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.01, SOURCE, fontsize=7)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(Path("figures") / "taux_de_plainte.png", dpi=150)
plt.close(fig)

# 2. Volumes : faits estimés par l'enquête et faits enregistrés, pour les atteintes comparables.
# Les champs ne coïncident pas exactement : voir les remarques dans le README.
CORRESPONDANCES = {
    "Cambriolages et tentatives": (
        ["Nombre de cambriolages et tentatives"],
        ["Cambriolages de logement"]),
    "Vols dans ou sur les véhicules": (
        ["Nombre de vols et tentatives de vol d’objets dans ou sur la voiture"],
        ["Vols dans les véhicules", "Vols d'accessoires sur véhicules"]),
    "Vols de véhicules": (
        ["Nombre de vols et tentatives de vol de voiture", "Nombre de vols et tentatives de vol de deux-roues à moteur"],
        ["Vols de véhicule"]),
}
ANNEES = ["2016", "2017", "2018"]
annuel = cvs[cvs["VENTILATION"].isna() & (cvs["NB_MILL_CUM"] == 1) & cvs["PERIODE_REF"].isin(ANNEES)]
metropole = ssmsi[~ssmsi["Code_departement"].str.startswith("97")]

lignes = []
for atteinte, (compteurs_cvs, indicateurs_ssmsi) in CORRESPONDANCES.items():
    for annee in ANNEES:
        valeurs = annuel[(annuel["COMPTEUR"].isin(compteurs_cvs)) & (annuel["PERIODE_REF"] == annee)]["VAL_DIFF"]
        if len(valeurs) < len(compteurs_cvs) or valeurs.isna().any():
            continue  # une composante n'est pas diffusée cette année-là
        enregistre = metropole[metropole["indicateur"].isin(indicateurs_ssmsi)
                               & (metropole["annee"] == int(annee))]["nombre"].sum()
        lignes.append({"atteinte": atteinte, "annee": annee,
                       "estime_enquete": valeurs.sum(), "enregistre": enregistre})
volumes = pd.DataFrame(lignes)
volumes["rapport"] = volumes["estime_enquete"] / volumes["enregistre"]
volumes.round(2).to_csv(Path("resultats") / "enquete_vs_enregistre.csv", index=False)
print("\nFaits estimés par l'enquête et faits enregistrés (France métropolitaine) :")
print(volumes.round(2).to_string(index=False))

synthese = volumes.groupby("atteinte").agg(
    rapport=("rapport", "mean"), annees=("annee", lambda a: f"{a.min()}-{a.max()}")
).sort_values("rapport")
fig, ax = plt.subplots(figsize=(9, 4))
barres = ax.barh(synthese.index + " (" + synthese["annees"] + ")", synthese["rapport"], color=BLEU, height=0.5)
ax.bar_label(barres, labels=[f"× {v:.1f}".replace(".", ",") for v in synthese["rapport"]], padding=4, fontsize=9)
ax.axvline(1, color="grey", linewidth=0.8, linestyle="--")
ax.set_xlim(0, synthese["rapport"].max() * 1.2)
ax.set_xlabel("Faits estimés par l'enquête / faits enregistrés (1 = autant)")
ax.set_title("Pour un fait enregistré, combien de faits subis ?")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.01, SOURCE, fontsize=7)
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig(Path("figures") / "enquete_vs_enregistre.png", dpi=150)
plt.close(fig)

print("\nGraphiques enregistrés dans le dossier figures/")
