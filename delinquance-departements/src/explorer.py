"""Explore la base départementale de la délinquance enregistrée (SSMSI)."""
from pathlib import Path
import pandas as pd

FICHIER = Path("data") / "delinquance_departements.csv"

# sep=None : pandas devine seul le séparateur (virgule ou point-virgule)
# encoding="utf-8-sig" : retire le BOM en tête du fichier SSMSI, sinon la
# première colonne s'appelle '\ufeff"Code_departement"' au lieu de 'Code_departement'
df = pd.read_csv(FICHIER, sep=None, engine="python", dtype=str, encoding="utf-8-sig")

print("Nombre de lignes et de colonnes :", df.shape)
print("\nNoms des colonnes :")
print(list(df.columns))
print("\nLes 5 premières lignes :")
print(df.head().to_string())

for col in df.columns:
    if col.lower() in ("annee", "indicateur", "unite_de_compte"):
        print(f"\nValeurs distinctes de '{col}' :")
        print(sorted(df[col].dropna().unique()))
