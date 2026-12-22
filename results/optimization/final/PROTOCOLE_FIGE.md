# Évaluation avant départ — protocole figé le 22 décembre 2026

Décision inscrite avant tout score sur le Test A. Les parties 1 à 4 sont validées. Sélection de variables et réglages V4 suspendus.

Chaque algorithme est évalué en V2 Baseline. Les variantes V3 suivantes sont les seules retenues, conformément à la décision de l’équipe. La logistique reste en V2 et ne sera comptée qu’une fois. Onze ajustements distincts, plus trois constantes naïves calculées sur Train.

| Objectif | Modèle | Variante retenue | Motif sur validation |
|---|---|---|---|
| Temps | RandomForestRegressor | advanced/combined | MAE de 79,280 min |
| Temps | XGBRegressor | advanced/frequency | MAE de 78,870 min, à 0,11 s du combiné avec moins de colonnes |
| Abandons | LogisticRegression | V2 uniquement | F1 de 0,224877, aucune amélioration V3 |
| Abandons | RandomForestClassifier | advanced/squared | F1 de 0,222678 contre 0,217599, mais rappel DNF en baisse de 56,52 % à 36,91 %, soit 3 317 abandons détectés en moins |
| Rang | LinearRegression | advanced/interactions | MAE de 451,189 places, écart minime avec V2 |
| Rang | XGBRegressor | advanced/frequency | MAE de 450,500 places |

Chaque variante advanced conserve les cinq dérivés Enriched. Les colonnes et paramètres exacts sont consignés dans [le plan](configurations.csv). Conserver les fonctions du notebook 15, la pondération équilibrée, le seuil DNF fixé à 0,5 inclus et la graine 42 pour les algorithmes concernés. Aucun choix ne sera révisé sur le Test.

Contrôler l’unicité et la disjonction des index d’origine, le partage externe commun, la réunion de Fit et Validation et les cibles A avant évaluation. En cas de défaut de séparation, interrompre le processus. Réapprendre tous les traitements et modèles sur chaque Train A complet dans son ordre initial. Appliquer uniquement les transformations apprises au Test correspondant, sans filtrage. Les médianes du temps et du rang et la classe majoritaire viennent de Train.

Mesures principales sur les mêmes observations par objectif et algorithme — MAE en minutes, F1 DNF avec classe 0, MAE en places sans correction. Présenter séparément les métriques historiques M. Les écarts Test moins Validation combinent le changement de lot et le réajustement. Aucun gain entre V1 et les autres familles, aucune validation croisée, aucun nouvel essai exploratoire sur Test.
