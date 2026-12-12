"""Télécharge la base départementale de la délinquance enregistrée (SSMSI, data.gouv.fr)."""
from pathlib import Path
import urllib.request

URL = "https://www.data.gouv.fr/api/1/datasets/r/2b27a675-e3bf-41ef-a852-5fb9ab483967"
DESTINATION = Path("data") / "delinquance_departements.csv"

DESTINATION.parent.mkdir(exist_ok=True)
urllib.request.urlretrieve(URL, DESTINATION)
print(f"Fichier téléchargé : {DESTINATION} ({DESTINATION.stat().st_size / 1e6:.1f} Mo)")
