"""Télécharge la base départementale de la délinquance enregistrée (SSMSI, data.gouv.fr)."""
from pathlib import Path
import urllib.request

URL = "https://www.data.gouv.fr/api/1/datasets/r/2b27a675-e3bf-41ef-a852-5fb9ab483967"
DESTINATION = Path("data") / "delinquance_departements.csv"

DESTINATION.parent.mkdir(exist_ok=True)
urllib.request.urlretrieve(URL, DESTINATION)
print(f"Fichier téléchargé : {DESTINATION} ({DESTINATION.stat().st_size / 1e6:.1f} Mo)")

import csv
import json

with urllib.request.urlopen("https://geo.api.gouv.fr/departements?fields=nom,code") as reponse:
    departements = json.load(reponse)

with open(Path("data") / "departements.csv", "w", newline="", encoding="utf-8") as f:
    ecrivain = csv.DictWriter(f, fieldnames=["code", "nom"])
    ecrivain.writeheader()
    ecrivain.writerows({"code": d["code"], "nom": d["nom"]} for d in departements)
print(f"Noms des départements téléchargés : {len(departements)}")

# Contours des départements (outre-mer compris), pour la carte
CONTOURS_URL = "https://raw.githubusercontent.com/gregoiredavid/france-geojson/master/departements-avec-outre-mer.geojson"
CONTOURS = Path("data") / "departements.geojson"
urllib.request.urlretrieve(CONTOURS_URL, CONTOURS)
print(f"Contours téléchargés : {CONTOURS} ({CONTOURS.stat().st_size / 1e6:.1f} Mo)")

# Enquêtes de victimation « Cadre de vie et sécurité » (SSMSI/Insee), résultats détaillés
CVS_URL = "https://www.data.gouv.fr/api/1/datasets/r/bc94340e-1de5-4380-9963-63f1326168db"
CVS = Path("data") / "victimation_cvs.csv"
urllib.request.urlretrieve(CVS_URL, CVS)
print(f"Enquêtes de victimation téléchargées : {CVS} ({CVS.stat().st_size / 1e6:.1f} Mo)")
