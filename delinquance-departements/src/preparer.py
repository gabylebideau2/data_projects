"""Nettoie la base départementale et la sauvegarde dans un format propre."""
from pathlib import Path
import pandas as pd

ENTREE = Path("data") / "delinquance_departements.csv"
SORTIE = Path("data") / "delinquance_propre.csv"

# encoding="utf-8-sig" : retire le BOM en tête du fichier SSMSI (voir explorer.py)
df = pd.read_csv(ENTREE, sep=None, engine="python", dtype=str, encoding="utf-8-sig")

# Les décimales sont écrites avec une virgule (0,0078) : on les convertit
df["taux_pour_mille"] = df["taux_pour_mille"].str.replace(",", ".").astype(float)

# Les colonnes de comptage deviennent des nombres
for col in ["annee", "nombre", "insee_pop", "insee_log"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("Valeurs manquantes par colonne :")
print(df.isna().sum())

# Vérification : taux du fichier = nombre / population (ou logements) x 1000
denominateur = df["insee_pop"].where(df["indicateur"] != "Cambriolages de logement", df["insee_log"])
taux_recalcule = df["nombre"] / denominateur * 1000
ecart_max = (taux_recalcule - df["taux_pour_mille"]).abs().max()
print(f"\nÉcart maximal entre le taux du fichier et le taux recalculé : {ecart_max:.6f}")

df.to_csv(SORTIE, index=False)
print(f"\nFichier propre sauvegardé : {SORTIE} ({len(df)} lignes)")
