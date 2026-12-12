# Délinquance enregistrée par département, 2016-2025

Comment ont évolué les crimes et délits enregistrés par la police et la gendarmerie en France depuis 2016, et quels départements sont les plus touchés ?

## Données
Base statistique départementale de la délinquance enregistrée, publiée par le SSMSI (service statistique du ministère de l'Intérieur) sur data.gouv.fr : 18 indicateurs, 101 départements (outre-mer compris), 2016 à 2025.

## Méthode
- Taux nationaux recalculés en sommant les faits et les populations des départements, pour 1 000 habitants (pour 1 000 logements pour les cambriolages).
- Contrôle : l'écart maximal entre les taux du fichier et les taux recalculés est de 0,000082, soit au plus 0,005 % en relatif, ce qui s'explique par l'arrondi.

## Résultats
![Évolution nationale](figures/evolution_nationale.png)

- Les violences sexuelles enregistrées progressent le plus : +148 % en taux entre 2016 et 2025.
- Violences physiques intrafamiliales : +120 % ; escroqueries : +74 %.
- Les vols violents sans arme reculent de 49 %, les cambriolages de 19 %.
- La chute de 2020 sur plusieurs indicateurs correspond à l'année des confinements.

![Top 15 cambriolages](figures/top15_cambriolages.png)

- En 2025, les taux de cambriolage les plus élevés sont en Guyane et dans le Cher. Le classement ne se limite pas aux grandes métropoles : des départements plutôt ruraux (Cher, Loir-et-Cher, Tarn-et-Garonne) y côtoient les Bouches-du-Rhône, la Haute-Garonne ou le Rhône, tandis que Paris (5,05 pour 1 000 logements) se situe sous la médiane départementale (5,49).

## Limites
1. **Délinquance enregistrée, pas délinquance réelle.** Une hausse peut traduire une hausse des plaintes plutôt que des faits. C'est probable pour les violences sexuelles et intrafamiliales : libération de la parole, faits anciens déclarés. Les enquêtes de victimation sont le complément nécessaire.
2. **Usage de stupéfiants.** L'amende forfaitaire délictuelle (AFD) n'existait pas en 2016. La baisse de 51 % de l'usage « hors AFD » vient surtout d'un basculement vers l'AFD. C'est l'indicateur global qu'il faut lire (+65 %).
3. **Nombres et taux.** Le premier graphique trace des nombres de faits, le tableau des taux. L'écart reste faible car la population varie peu (violences sexuelles : indice 254,5 en nombre, +148 % en taux).
4. **Outre-mer.** Les départements d'outre-mer sont inclus. Leurs taux s'expliquent par des contextes très différents de la métropole.

## Reproduire
```bash
pip install -r requirements.txt
python src/telecharger.py
python src/preparer.py
python src/analyser.py
```
