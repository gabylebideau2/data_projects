"""Cartes des taux départementaux (métropole + vignettes pour l'outre-mer)."""
from pathlib import Path
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
import pandas as pd

df = pd.read_csv(Path("data") / "delinquance_propre.csv", dtype={"Code_departement": str})
contours = gpd.read_file(Path("data") / "departements.geojson")
Path("figures").mkdir(exist_ok=True)
SOURCE = ("Source : SSMSI, bases statistiques départementales (data.gouv.fr) ; "
          "contours : IGN Admin Express via france-geojson")

# Rampe séquentielle à une seule teinte (bleu clair -> bleu foncé)
BLEUS = LinearSegmentedColormap.from_list(
    "bleus", ["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]
)

# Chaque territoire est projeté dans un système adapté (en mètres) pour ne pas être déformé
PROJECTIONS = {
    "metropole": 2154,  # Lambert-93
    "971": 5490,        # Guadeloupe, UTM 20N
    "972": 5490,        # Martinique, UTM 20N
    "973": 2972,        # Guyane, UTM 22N
    "974": 2975,        # La Réunion, UTM 40S
    "976": 4471,        # Mayotte, UTM 38S
}
NOMS_DOM = {"971": "Guadeloupe", "972": "Martinique", "973": "Guyane", "974": "La Réunion", "976": "Mayotte"}


def carte(indicateur, annee, unite, fichier):
    donnees = df[(df["indicateur"] == indicateur) & (df["annee"] == annee)]
    carto = contours.merge(donnees, left_on="code", right_on="Code_departement", how="left")
    manquants = carto["taux_pour_mille"].isna().sum()
    if manquants:
        print(f"  Attention : {manquants} département(s) sans donnée pour {indicateur}")

    # Même échelle de couleurs pour la métropole et l'outre-mer
    norme = Normalize(vmin=carto["taux_pour_mille"].min(), vmax=carto["taux_pour_mille"].max())
    style = dict(column="taux_pour_mille", cmap=BLEUS, norm=norme, edgecolor="white", linewidth=0.4)

    fig = plt.figure(figsize=(9, 9))
    ax = fig.add_axes([0.02, 0.08, 0.76, 0.84])
    metro = carto[~carto["code"].str.startswith("97")].to_crs(PROJECTIONS["metropole"])
    metro.plot(ax=ax, **style)
    ax.set_axis_off()

    # Zoom sur Paris et la petite couronne, trop petits à l'échelle de la France
    zoom = fig.add_axes([0.03, 0.14, 0.17, 0.17])
    metro[metro["code"].isin(["75", "92", "93", "94"])].plot(ax=zoom, **style)
    zoom.set_title("Paris et petite couronne", fontsize=8)
    zoom.set_axis_off()

    # Vignettes de l'outre-mer, empilées à droite
    for i, code in enumerate(NOMS_DOM):
        axe = fig.add_axes([0.80, 0.78 - i * 0.165, 0.17, 0.13])
        carto[carto["code"] == code].to_crs(PROJECTIONS[code]).plot(ax=axe, **style)
        axe.set_title(NOMS_DOM[code], fontsize=8)
        axe.set_axis_off()

    barre = fig.add_axes([0.12, 0.07, 0.56, 0.02])
    fig.colorbar(plt.cm.ScalarMappable(norm=norme, cmap=BLEUS), cax=barre, orientation="horizontal")
    barre.set_xlabel(unite, fontsize=9)
    barre.tick_params(labelsize=8)

    fig.suptitle(f"{indicateur}, {annee}", fontsize=13, y=0.97)
    fig.text(0.01, 0.01, SOURCE, fontsize=7)
    fig.savefig(Path("figures") / fichier, dpi=150)
    plt.close(fig)
    print(f"Carte enregistrée : figures/{fichier}")


derniere = df["annee"].max()
carte("Cambriolages de logement", derniere, "Pour 1 000 logements", "carte_cambriolages.png")
carte("Violences physiques intrafamiliales", derniere, "Pour 1 000 habitants", "carte_violences_intrafamiliales.png")
