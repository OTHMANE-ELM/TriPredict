# TriPredict — Bilan de la référence V2

22 décembre 2026 · Famille A · Prédiction avant départ · Validation interne

## Cadre de comparaison

Les nouvelles expériences utilisent les mêmes inscriptions et cibles par objectif. Le [notebook 11](../../../notebooks/optimization/11_Preparation_Reference_V2.ipynb) part exclusivement des trois Train intermédiaires. Le partage externe reste en place. Le Test n’intervient dans aucun calcul prédictif. Les vérifications historiques par SHA-256 ne lisent que des octets.

Une seule séparation interne par objectif avec `train_test_split`, 20 % de validation, mélange activé, graine 42 et stratification uniquement pour le statut. Les index ordonnés ont été contrôlés après relecture. Ils sont uniques, disjoints et couvrent chaque Train. Réutiliser les fichiers `fit_index.csv` et `validation_index.csv` de V2 avec `.loc` pour V3 et V4. Ne pas refaire de tirage.

| Objectif | Train | Fit | Validation | Colonnes | Lignes de validation avec modalité inconnue |
|---|---:|---:|---:|---:|---:|
| Temps en secondes | 711 846 | 569 476 | 142 370 | 571 | 36 |
| Finisher 1 ou DNF 0 | 798 462 | 638 769 | 159 693 | 616 | 40 |
| Rang général | 712 182 | 569 745 | 142 437 | 557 | 50 |

Seuls Country, Gender et Division sont encodés. Le mode de Country, United States dans chaque Fit, remplace le pays absent. Les deux autres champs reçoivent « Non renseigné ». Chaque encodeur One-Hot est ajusté sur son Fit. Une modalité inconnue laisse à zéro le bloc concerné. Les matrices CSR float32 gardent toutes les lignes. Après relecture des 24 fichiers, chaque cible et chaque ligne encodée concordent avec le Train source. Aucune valeur manquante ou infinie dans les cibles et matrices.

## Réglages fixés avant les scores

| Modèle | Réglages explicites |
|---|---|
| RandomForestRegressor | 40 arbres, profondeur 14, feuille minimale 10, fraction de variables 0,3 |
| XGBRegressor pour le temps | 100 arbres, profondeur 5, taux 0,1, hist, reg:squarederror |
| LogisticRegression | class_weight=balanced, max_iter=500 |
| RandomForestClassifier | 40 arbres, profondeur 14, feuille minimale 10, max_features=sqrt, class_weight=balanced |
| LinearRegression | n_jobs=1, intercept par défaut |
| XGBRegressor pour le rang | Mêmes paramètres que pour le temps |

Graine 42 pour les modèles qui l’acceptent, deux tâches pour les forêts et XGBoost. Les notebooks affichent les paramètres complets via `get_params()` avant l’ajustement. Le [registre complet](reference_results.csv) les reprend dans la colonne `parameters` avec null pour les NaN de configuration. Le temps en secondes mesure chaque ajustement une seule fois et se répète sur ses deux lignes. Pour les références naïves, il mesure le calcul de la constante sur Fit.

Les réglages et la pondération équilibrée des deux classifieurs restent fixes en V3. Aucune recherche, validation croisée ou interruption guidée par la validation. Le classement est évalué sans arrondi ni correction. La comparaison des erreurs porte sur les mêmes observations au sein de chaque objectif.

## Temps total

[Résultats détaillés](regression_results.csv) · [Notebook](../../../notebooks/optimization/12_Regression_Reference_V2.ipynb)

| Modèle | Lot | Durée (s) | mae | mae minutes | mse | rmse | r2 |
|---|---|---:|---:|---:|---:|---:|---:|
| Naïf | Fit | 0,01805 | 5509,49618 | 91,82494 | 44912838,11433 | 6701,70412 | -0,00331 |
| Naïf | Validation | 0,01805 | 5515,77780 | 91,92963 | 45057117,41663 | 6712,45986 | -0,00317 |
| RandomForestRegressor | Fit | 47,39265 | 4816,10592 | 80,26843 | 34837653,30073 | 5902,34303 | 0,22176 |
| RandomForestRegressor | Validation | 47,39265 | 4826,22930 | 80,43715 | 35011877,55704 | 5917,08353 | 0,22048 |
| XGBRegressor | Fit | 6,68289 | 4759,76074 | 79,32935 | 34025832,00000 | 5833,16650 | 0,23989 |
| XGBRegressor | Validation | 6,68289 | 4768,47070 | 79,47451 | 34169420,00000 | 5845,46143 | 0,23924 |

La médiane du Fit (45 157 secondes) donne une MAE de 91,93 minutes en validation. La forêt obtient 80,44 minutes et XGBoost 79,47. Pour les deux modèles, l’écart Fit–Validation reste inférieur à 0,2 minute. Les erreurs demeurent importantes sur les deux lots. Les trois champs d’inscription ne suffisent pas à estimer précisément le temps individuel.

![Temps total](../../../figures/optimization/v2/regression_erreurs.png)

## Détection des abandons

[Résultats détaillés](classification_results.csv) · [Notebook](../../../notebooks/optimization/13_Classification_Reference_V2.ipynb)

La classe positive est DNF (0). On compare P(DNF) au seuil de 0,5, égalité incluse. Pour l’AUC, on utilise le score continu et l’indicateur y = 0. Les matrices donnent les effectifs réels en lignes et prédits en colonnes, DNF puis Finisher. La précision sans alerte est fixée à zéro.

| Modèle | Lot | Durée (s) | accuracy | precision dnf | recall dnf | f1 dnf | balanced accuracy | roc auc dnf |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Naïf | Fit | 0,00137 | 0,89409 | 0,00000 | 0,00000 | 0,00000 | 0,50000 | 0,50000 |
| Naïf | Validation | 0,00137 | 0,89408 | 0,00000 | 0,00000 | 0,00000 | 0,50000 | 0,50000 |
| LogisticRegression | Fit | 2,83015 | 0,59204 | 0,14001 | 0,55460 | 0,22358 | 0,57554 | 0,61109 |
| LogisticRegression | Validation | 2,83015 | 0,59119 | 0,14069 | 0,55989 | 0,22488 | 0,57739 | 0,61382 |
| RandomForestClassifier | Fit | 16,68592 | 0,57016 | 0,13515 | 0,56646 | 0,21823 | 0,56853 | 0,60347 |
| RandomForestClassifier | Validation | 16,68592 | 0,56950 | 0,13474 | 0,56521 | 0,21760 | 0,56761 | 0,60509 |

Prédire toujours Finisher donne 89,41 % d’accuracy et ne détecte aucun DNF. La logistique atteint un F1 DNF de 0,2249 en validation contre 0,2236 sur Fit. Elle repère 9 470 abandons sur 16 914, avec 57 840 fausses alertes. La forêt détecte 90 abandons supplémentaires mais ajoute 3 554 fausses alertes. Les F1 proches entre Fit et Validation ne montrent pas de surapprentissage marqué. La faible précision limite l’utilité des alertes. Les scores pondérés ne sont pas des probabilités calibrées.

![Détection des abandons](../../../figures/optimization/v2/classification_confusion.png)

## Rang général

[Résultats détaillés](ranking_results.csv) · [Notebook](../../../notebooks/optimization/14_Ranking_Reference_V2.ipynb)

| Modèle | Lot | Durée (s) | mae | negative predictions | spearman | rmse | r2 |
|---|---|---:|---:|---:|---:|---:|---:|
| Naïf | Fit | 0,00959 | 489,61892 | 0 | — | 596,35258 | -0,01973 |
| Naïf | Validation | 0,00959 | 490,09254 | 0 | — | 597,85545 | -0,02162 |
| LinearRegression | Fit | 9,14238 | 450,37344 | 2800 | 0,36487 | 546,30579 | 0,14424 |
| LinearRegression | Validation | 9,14238 | 451,20270 | 636 | 0,36581 | 547,33386 | 0,14375 |
| XGBRegressor | Fit | 6,18843 | 452,22531 | 22 | 0,35912 | 547,88672 | 0,13928 |
| XGBRegressor | Validation | 6,18843 | 452,95477 | 5 | 0,35956 | 549,04456 | 0,13839 |

La médiane de 794 places donne une MAE de 490,09 places en validation. La régression linéaire atteint 451,20 places contre 452,95 pour XGBoost. L’écart Fit–Validation reste inférieur à une place pour chacun. La corrélation de Spearman reste modeste et le rang dépend du peloton. La régression linéaire prédit 2 800 rangs négatifs sur Fit et 636 en validation, contre 22 et 5 pour XGBoost. Ces valeurs impossibles ont été conservées dans toutes les mesures.

![Rang général](../../../figures/optimization/v2/ranking_erreurs.png)

## Reproductibilité

Environnement dédié créé avec uv sous Python 3.12.16, noyau tripredict-optimization. Les 45 paquets sont compatibles selon uv. Imports et essai synthétique XGBoost réussis. Versions directes du [fichier de dépendances](../../../requirements_optimization.txt) vérifiées.

numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, scikit-learn 1.10.0, joblib 1.6.0, xgboost 3.5.0, matplotlib 3.11.2, seaborn 0.13.2, ipykernel 7.4.0.

Les six modèles ont été rechargés avec leur propre préparation. Les prédictions ou scores DNF sur les 100 premières inscriptions de chaque validation concordent avec ceux obtenus avant sauvegarde.

### SHA-256 des fichiers de partitions et des cibles ordonnées

| Objectif | Fichier | SHA-256 |
|---|---|---|
| regression | fit_index.csv | `d469fb55d790058463ffd2252d070f855ff6158d2215b9914d16e5bb94d86eb8` |
| regression | validation_index.csv | `f29f832f9ee6f7adb7f878e12be43cafafdde7a871ce7512d58863be916bc25c` |
| regression | y_fit.csv | `0f87c8560c95ba9cb7e48923919df2868bc98865a3bae9595a946bc7a476c2bc` |
| regression | y_validation.csv | `1fd61e8193e2bd4c4951270d3c7cfe0535d98ec325e12b165404e123dd5622ca` |
| classification | fit_index.csv | `ee4ba276fd02de34f20d9ca04ff51788c10e4fd1ae69f4a2e97f1fcaaa32ad88` |
| classification | validation_index.csv | `368ddb442acedf689941fe6e5f8413a137b8426ab8619424ae5c29b1a4ad7663` |
| classification | y_fit.csv | `4af31155a6032b7f7ccc391e8e93cd3f1d6783f7e9802452df0fd93e0fdac68d` |
| classification | y_validation.csv | `ae7561fc6c2b4716241ac77e6d309a1300410d512de0b4bd38dd94437181ec38` |
| ranking | fit_index.csv | `ee4f35b53c843082e1ac182872c7f3eead9a067f486d7233b6baad3b101e8569` |
| ranking | validation_index.csv | `73340eb797c0482f7392ab0c4875700aa8eef43245b6128a92ec2be60452ec6d` |
| ranking | y_fit.csv | `2305bc4b29461e5d2a87f6e66ba3e9a77ef34dc9d6ae27f192474dc9be48e9b0` |
| ranking | y_validation.csv | `e0d30285736744b8ff030e40d4be031f391259f8d15fa7df8391588ce40bfaa4` |

## V1 historique et limites

Les [résultats V1](../initial_results.csv) concernent la famille M et une validation interne influencée par la préparation sur tout le Train. Les populations, les partitions et les réglages diffèrent. Aucun gain V1–V2 ne peut être attribué à une intervention isolée. V2 fournit le point de départ des comparaisons contrôlées.

La séparation par inscription permet des athlètes et des courses communs entre partitions. Une validation unique ne mesure pas la variabilité entre tirages. Les trois variables disponibles avant le départ décrivent peu la condition physique ou les caractéristiques du parcours.
