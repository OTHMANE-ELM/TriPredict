# TriPredict — Apport des variables V3

**Protocole** · Famille A, avant départ, validation interne unique de V2. Les résultats de la course courante, noms, liens, dossards et identifiants sont exclus des entrées. Le temps reste exprimé en secondes, la classe DNF vaut 0 et le rang reste brut. Aucun réglage, nouveau découpage ou score Test.

## Expériences contrôlées

Le [plan des cinq essais](feature_experiments.csv) a été écrit par le [notebook 15](../../../notebooks/optimization/15_Feature_Engineering_V3.ipynb) avant les entraînements. Les six références V2 proviennent de [leur registre](../v2/reference_results.csv). Les mêmes six algorithmes sont réajustés successivement pour chacun des cinq essais. Leurs paramètres complets sont comparés à ceux du registre avant apprentissage. Les classifieurs restent équilibrés avec seuil DNF de 0,5, égalité incluse. L’AUC utilise la colonne de probabilité de la classe 0 face à l’indicateur de DNF. Les rangs négatifs restent inclus.

| Essai | Ajout à la référence | Temps | Statut | Rang |
|---|---|---:|---:|---:|
| V2 | Country, Gender, Division encodés | 571 | 616 | 557 |
| V3.1 Enriched | V2 + les cinq dérivés historiques | 576 | 621 | 562 |
| Carré | Enriched + Age_squared | 577 | 622 | 563 |
| Fréquences | Enriched + Country_frequency et Division_frequency | 578 | 623 | 564 |
| Interactions | Enriched + Gender_Age, Country_Division, Gender_Professional | 579 | 624 | 565 |
| Combiné | Enriched + les six ajouts avancés | 582 | 627 | 568 |

Chaque cellule numérique donne la largeur totale. Les matrices creuses V2 sont conservées. Seuls les deux blocs supplémentaires de onze colonnes par objectif sont stockés dans `data/optimized/v3/<objectif>/`, avec la préparation commune et les listes ordonnées par expérience. Pour reproduire une transformation, appliquer la préparation V2, puis la fonction construire du notebook 15 avec la préparation V3 et retenir les ajouts du plan dans l’ordre. Les modèles et leurs chemins figurent dans les CSV. Chaque fichier modèle a été relu et contrôlé sur les 100 premières observations de validation.

| Objectif | Fit | Validation | Milieu absent sur Fit | Couples pays–division sur Fit |
|---|---:|---:|---:|---:|
| Temps | 569 476 | 142 370 | 2,112 % | 3 433 |
| Statut | 638 769 | 159 693 | 2,448 % | 3 718 |
| Rang | 569 745 | 142 437 | 2,116 % | 3 417 |

Les statistiques et graphiques descriptifs portent sur Fit uniquement. La division est interprétée comme dans les notebooks 02 à 04. La médiane du milieu des tranches fermées vaut 42 dans chaque Fit. Il s’agit d’une approximation de catégorie. Les paramètres d’imputation, moyennes, échelles et fréquences sont appris sur Fit seul. Une fréquence inconnue vaut zéro. Les indicateurs professionnels et relais inconnus valent zéro avec Division_incertaine à 1. Tous les blocs sont finis et alignés avec les index ordonnés V2.

Le [dictionnaire](feature_dictionary.csv) détaille calcul, disponibilité, risque, intérêt et taux d’absence avant et après traitement. Les cases vides indiquent des taux non mesurables ou des variables non construites. Les fréquences marginales sont des fonctions des modalités déjà encodées. Gender_frequency apporterait surtout une nouvelle représentation des quelques modalités de genre et n’a pas été testé. Les interactions utilisent l’indicateur Female, le milieu standardisé et le statut professionnel. Le couple pays–division est résumé par sa fréquence conjointe, avec perte d’identité entre couples de même fréquence.

Sur Fit, la fréquence du pays a une corrélation de Spearman de 0,2105 avec le temps et le statut professionnel de −0,1967 avec le rang. Pour les DNF, aucune corrélation absolue des ajouts ne dépasse 0,07. Le carré et le milieu ont les mêmes rangs. Age_absent est exactement la somme de Is_professional, Is_relay et Division_incertaine. Les indicateurs rares sortent souvent des bornes IQR car leurs quartiles sont nuls. Aucune ligne retirée.

## Résultats sur validation

Les gains comparent chaque essai au même algorithme V2 sur les mêmes lignes. Un signe positif signifie une amélioration. Pour l’erreur, on soustrait la MAE V3 de la MAE V2 et on divise ce gain par la MAE V2 pour le pourcentage. Le temps est présenté en minutes dans le tableau, en secondes et en minutes dans le CSV. Pour F1 et R², on multiplie la différence V3 moins V2 par 100. Une différence de points n’est pas une variation relative.

Le [registre comparatif](comparison_v2_v3.csv) contient Fit et Validation, les configurations et toutes les dégradations. La colonne de gain contre Enriched isole l’effet supplémentaire de chaque famille dans ce protocole. Les différences de largeur peuvent modifier les sous-ensembles de variables tirés par les forêts même à paramètres constants.

### Temps

[Résultats complets](regression_results.csv)

| Modèle | Essai | MAE min V2 | MAE min V3 | Gain | Gain % | Δ R² en points | Gain sur Enriched |
|---|---|---:|---:|---:|---:|---:|---:|
| RandomForestRegressor | Enriched | 80,43715 | 79,84590 | +0,59126 | +0,73506 | +0,88932 | +0,00000 |
| RandomForestRegressor | Carré | 80,43715 | 79,85033 | +0,58682 | +0,72954 | +0,87602 | -0,00443 |
| RandomForestRegressor | Fréquences | 80,43715 | 79,33619 | +1,10096 | +1,36873 | +1,75995 | +0,50971 |
| RandomForestRegressor | Interactions | 80,43715 | 79,63549 | +0,80166 | +0,99663 | +1,28064 | +0,21040 |
| RandomForestRegressor | Combiné | 80,43715 | 79,27993 | +1,15723 | +1,43867 | +1,83896 | +0,56597 |
| XGBRegressor | Enriched | 79,47451 | 79,06932 | +0,40519 | +0,50984 | +0,52514 | +0,00000 |
| XGBRegressor | Carré | 79,47451 | 79,06932 | +0,40519 | +0,50984 | +0,52514 | +0,00000 |
| XGBRegressor | Fréquences | 79,47451 | 78,87045 | +0,60406 | +0,76007 | +0,81248 | +0,19887 |
| XGBRegressor | Interactions | 79,47451 | 79,05032 | +0,42419 | +0,53375 | +0,56462 | +0,01900 |
| XGBRegressor | Combiné | 79,47451 | 78,86868 | +0,60583 | +0,76229 | +0,82399 | +0,20063 |

![Comparaison Temps](../../../figures/optimization/v3/regression_comparaison.png)

### Abandons

[Résultats complets](classification_results.csv)

| Modèle | Essai | F1 V2 | F1 V3 | Gain en points | Gain sur Enriched en points | Précision | Rappel |
|---|---|---:|---:|---:|---:|---:|---:|
| LogisticRegression | Enriched | 0,2248765 | 0,2247585 | -0,01180 | +0,00000 | 0,14052 | 0,56119 |
| LogisticRegression | Carré | 0,2248765 | 0,2246965 | -0,01801 | -0,00620 | 0,14053 | 0,56019 |
| LogisticRegression | Fréquences | 0,2248765 | 0,2247774 | -0,00991 | +0,00190 | 0,14057 | 0,56054 |
| LogisticRegression | Interactions | 0,2248765 | 0,2246256 | -0,02509 | -0,01328 | 0,14026 | 0,56362 |
| LogisticRegression | Combiné | 0,2248765 | 0,2248126 | -0,00639 | +0,00541 | 0,14039 | 0,56385 |
| RandomForestClassifier | Enriched | 0,2175991 | 0,2211954 | +0,35963 | +0,00000 | 0,15046 | 0,41746 |
| RandomForestClassifier | Carré | 0,2175991 | 0,2226780 | +0,50789 | +0,14826 | 0,15943 | 0,36910 |
| RandomForestClassifier | Fréquences | 0,2175991 | 0,2202216 | +0,26224 | -0,09738 | 0,14435 | 0,46423 |
| RandomForestClassifier | Interactions | 0,2175991 | 0,2193698 | +0,17707 | -0,18256 | 0,13991 | 0,50775 |
| RandomForestClassifier | Combiné | 0,2175991 | 0,2185443 | +0,09451 | -0,26511 | 0,14058 | 0,49066 |

![Comparaison Abandons](../../../figures/optimization/v3/classification_comparaison.png)

### Classement

[Résultats complets](ranking_results.csv)

| Modèle | Essai | MAE places V2 | MAE places V3 | Gain | Gain % | Δ R² en points | Gain sur Enriched |
|---|---|---:|---:|---:|---:|---:|---:|
| LinearRegression | Enriched | 451,20270 | 451,20264 | +0,00006 | +0,00001 | +0,00013 | +0,00000 |
| LinearRegression | Carré | 451,20270 | 451,26038 | -0,05768 | -0,01278 | -0,02902 | -0,05774 |
| LinearRegression | Fréquences | 451,20270 | 451,21204 | -0,00934 | -0,00207 | -0,00266 | -0,00940 |
| LinearRegression | Interactions | 451,20270 | 451,18945 | +0,01324 | +0,00294 | +0,00218 | +0,01318 |
| LinearRegression | Combiné | 451,20270 | 451,87875 | -0,67606 | -0,14983 | -3,46918 | -0,67612 |
| XGBRegressor | Enriched | 452,95477 | 451,32285 | +1,63193 | +0,36028 | +0,40036 | +0,00000 |
| XGBRegressor | Carré | 452,95477 | 451,32285 | +1,63193 | +0,36028 | +0,40036 | +0,00000 |
| XGBRegressor | Fréquences | 452,95477 | 450,49985 | +2,45493 | +0,54198 | +0,61864 | +0,82300 |
| XGBRegressor | Interactions | 452,95477 | 451,22861 | +1,72617 | +0,38109 | +0,42880 | +0,09424 |
| XGBRegressor | Combiné | 452,95477 | 450,57153 | +2,38324 | +0,52615 | +0,59897 | +0,75131 |

![Comparaison Classement](../../../figures/optimization/v3/ranking_comparaison.png)

## Lecture des résultats

### Temps

Les cinq essais réduisent la MAE des deux régressions face à V2. La forêt passe de 80,44 à 79,28 minutes avec le bloc combiné, soit 69,43 secondes gagnées. XGBoost passe de 79,47 à 78,87 minutes, soit 36,35 secondes de moins (0,76 %). Le gain de R² pour ce dernier est de 0,824 point. Son écart Fit–Validation reste proche de 0,17 minute.

Par rapport à Enriched, les fréquences seules réduisent la MAE de XGBoost de 11,93 secondes. La combinaison complète ne gagne ensuite que 0,11 seconde sur les fréquences. Le carré seul ne change pas sa MAE et dégrade celle de la forêt de 0,27 seconde face à Enriched. Les fréquences méritent donc un examen prioritaire en partie 5. Ces petits écarts sur un tirage unique ne démontrent pas une supériorité générale.

### Abandons

La logistique V2 garde le meilleur F1 DNF (0,224877). Sa meilleure variante V3, le bloc combiné, atteint 0,224813, soit −0,0064 point. Elle détecte 67 abandons supplémentaires, mais produit 553 fausses alertes de plus. Les cinq essais de la logistique restent très proches de V2.

La forêt atteint son meilleur F1 avec Enriched et le carré (0,222678 contre 0,217599 en V2, soit +0,508 point). Sa précision passe de 13,47 % à 15,94 % mais son rappel chute de 56,52 % à 36,91 %. Elle repère 3 317 abandons de moins. Le F1 de cette variante est de 0,21886 sur Fit. Les faibles écarts entre lots ne résolvent pas la difficulté à reconnaître les DNF. Garder le seuil de 0,5 et examiner conjointement F1, rappel et précision en partie 5.

### Classement

XGBoost avec Enriched et les fréquences passe de 452,95 à 450,50 places de MAE en validation (gain de 2,45 places, +0,619 point de R²). Sa MAE sur Fit est de 449,78. Il donne 11 prédictions négatives contre 5 pour V2. Le bloc combiné arrive à 450,57 places avec 5 prédictions négatives.

Pour la régression linéaire, les interactions ne gagnent que 0,013 place. Le bloc combiné perd 0,676 place et 3,469 points de R². Il donne 603 rangs négatifs dont un minimum de −38 846 environ. Une seule observation représente 3,60 % de la somme des erreurs quadratiques, ce qui explique la forte sensibilité du R². Cette instabilité justifie d’examiner les redondances et les catégories inconnues en partie 5. Aucune prédiction n’a été corrigée.

## V3.3 · Décision de faisabilité

Le ZIP local d’origine contient results.csv, races.csv et series.csv. Le SHA-256 de results.csv est identique à celui du brut A. Les 587 valeurs de raceID du Fit de chaque objectif correspondent chacune à un id distinct de races.csv. On ne trouve que year (2002 à 2024), sans mois, jour ni heure. Le fichier series.csv décrit les lieux et les séries. Le fichier race_year.csv de l’étude, enregistré dans `results/optimization/v3/historical/`, reprend seulement id renommé raceID et year.

Après tri par raceID, l’année recule 48 fois. Parmi les identifiants renseignés, les participations multiples dans une même année concernent 42 715 lignes de Fit en régression, 53 977 en classification et 42 904 pour le rang. Une année antérieure garantirait l’antériorité des seules courses de cette année, mais ignorerait les départs passés de la même année. L’application à trois champs ne fournit ni historique daté ni identité vérifiée. La variante historique reste donc à l’étude. Aucun prédicteur historique n’a été construit.

Pour une future étude, il faudra un identifiant fiable et des dates de départ confirmées. Pour chaque observation, filtrer uniquement les courses du même athlète dans le Fit autorisé, distinctes de la course courante et strictement antérieures. Appliquer cette règle aussi à Validation. Aucune contribution de Validation ou du Test. Ne jamais regrouper les identifiants manquants. Garder les débutants, imputer les absences à partir de Fit et signaler History_available. Le taux de DNF exigerait une source de départs incluant les abandons, absents des Fit de temps et de rang. Ne pas importer des résultats d’un autre objectif dont les partitions diffèrent.

## Pistes pour la partie 5

Examiner les fréquences en priorité pour le temps et le rang avec XGBoost. Le bloc combiné gagne 36,35 secondes pour le temps face à V2, mais seulement 0,11 seconde face à Enriched avec fréquences. Pour le rang, les fréquences avec Enriched gagnent 2,45 places sur XGBoost V2. Le bloc complet dégrade la régression linéaire de 0,676 place et produit une valeur extrême d’environ −38 846. Examiner les dépendances entre colonnes et le traitement des modalités rares.

Pour le statut, aucune variante ne dépasse le F1 de la logistique V2. La forêt gagne 0,508 point de F1 avec Enriched et le carré mais son rappel recule de 56,52 % à 36,91 %. Comparer le coût en abandons manqués et en fausses alertes. Les faibles écarts sur une validation unique restent exploratoires. Aucune sélection formelle ni modification du seuil dans cette partie.