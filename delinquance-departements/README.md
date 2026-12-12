# Délinquance enregistrée par département, 2016-2025

Comment ont évolué les crimes et délits enregistrés par la police et la gendarmerie en France depuis 2016, et quels départements sont les plus touchés ?

## Données
Base statistique départementale de la délinquance enregistrée, publiée par le SSMSI (service statistique du ministère de l'Intérieur) sur data.gouv.fr : 18 indicateurs, 101 départements (outre-mer compris), 2016 à 2025.

Pour la comparaison avec la délinquance subie : enquêtes de victimation « Cadre de vie et sécurité » (CVS, SSMSI-Insee), résultats détaillés publiés sur data.gouv.fr. Elles couvrent les faits de 2006 à 2018, en France métropolitaine.

Contours des départements : IGN Admin Express, via le dépôt france-geojson.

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

![Carte des cambriolages](figures/carte_cambriolages.png)

- En 2025, les taux de cambriolage les plus élevés sont en Guyane et dans le Cher. Le classement ne se limite pas aux grandes métropoles : des départements plutôt ruraux (Cher, Loir-et-Cher, Tarn-et-Garonne) y côtoient les Bouches-du-Rhône, la Haute-Garonne ou le Rhône, tandis que Paris (5,05 pour 1 000 logements) se situe sous la médiane départementale (5,49).

![Carte des violences physiques intrafamiliales](figures/carte_violences_intrafamiliales.png)

- Les violences physiques intrafamiliales enregistrées dessinent une autre géographie : les taux les plus élevés sont dans le Pas-de-Calais (6,17 pour 1 000 habitants) et dans quatre départements d'outre-mer (Mayotte faisant exception), devant la Seine-Saint-Denis ; les plus faibles sont dans le Massif central (Aveyron, Cantal, Lozère, Puy-de-Dôme) et en Corse-du-Sud.

## Délinquance enregistrée et délinquance subie
L'enquête CVS interroge des ménages sur les atteintes qu'ils ont subies, qu'ils les aient signalées ou non. Elle permet de mesurer une partie de l'écart avec les chiffres de la police et de la gendarmerie.

![Taux de plainte](figures/taux_de_plainte.png)

- Une victime sur deux seulement porte plainte pour un cambriolage (51 %) ou un vol de voiture (50 %). Pour les vols de vélo (20 %) et les actes de vandalisme contre la voiture (18 %) ou le logement (11 %), la grande majorité des faits n'arrive jamais jusqu'aux services.
- Les taux les plus élevés concernent les vols de véhicules et les cambriolages (deux-roues à moteur : 66 %), sans doute parce qu'une plainte est souvent nécessaire pour être indemnisé par l'assurance ; c'est une hypothèse, que ces données ne permettent pas de vérifier directement.

![Enquête et faits enregistrés](figures/enquete_vs_enregistre.png)

- Pour les atteintes comparables, l'enquête estime environ deux fois plus de faits que ce qui est enregistré, en France métropolitaine : 2,4 fois pour les cambriolages (2016-2018), 2,1 fois pour les vols de véhicules (2016-2017), 1,9 fois pour les vols dans ou sur les véhicules (2016-2018).
- Remarques sur ce rapprochement : l'enquête ne couvre que la résidence principale et la voiture des ménages, alors que les chiffres enregistrés incluent les résidences secondaires et tous les véhicules ; l'écart réel est donc plutôt plus grand. Les années 2018 des vols de deux-roues ne sont pas diffusées, d'où la période 2016-2017. Les valeurs détaillées sont dans `resultats/enquete_vs_enregistre.csv` et `resultats/taux_de_plainte.csv`.
- L'enquête CVS s'arrête aux faits de 2018 ; elle a été remplacée par l'enquête « Vécu et ressenti en matière de sécurité » (VRS), dont les résultats détaillés ne sont pas publiés sur data.gouv.fr sous cette forme (vérifié en décembre 2026). On ne peut donc pas vérifier avec ces données si la hausse des violences sexuelles et intrafamiliales enregistrées depuis 2019 vient d'une hausse des plaintes.

## Limites
1. **Délinquance enregistrée, pas délinquance réelle.** Une hausse peut traduire une hausse des plaintes plutôt que des faits. C'est probable pour les violences sexuelles et intrafamiliales : libération de la parole, faits anciens déclarés. Les enquêtes de victimation sont le complément nécessaire : voir la section précédente.
2. **Usage de stupéfiants.** L'amende forfaitaire délictuelle (AFD) n'existait pas en 2016. La baisse de 51 % de l'usage « hors AFD » vient surtout d'un basculement vers l'AFD. C'est l'indicateur global qu'il faut lire (+65 %).
3. **Nombres et taux.** Le premier graphique trace des nombres de faits, le tableau des taux. L'écart reste faible car la population varie peu (violences sexuelles : indice 254,5 en nombre, +148 % en taux).
4. **Outre-mer.** Les départements d'outre-mer sont inclus. Leurs taux s'expliquent par des contextes très différents de la métropole.

## Reproduire
```bash
pip install -r requirements.txt
python src/telecharger.py
python src/preparer.py
python src/analyser.py
python src/carte.py
python src/victimation.py
```
