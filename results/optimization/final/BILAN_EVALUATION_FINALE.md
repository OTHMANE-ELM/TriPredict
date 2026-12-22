# TriPredict — Bilan final de l’approche avant départ

22 décembre 2026 · Famille A · Évaluation externe après réajustement sur Train complet

## Décision et portée

Les configurations ont été [figées avant les scores Test](PROTOCOLE_FIGE.md). Le [plan détaillé](configurations.csv) distingue six références V2 et cinq variantes V3. La régression logistique reste en V2. Le carré de la forêt de classification est ajouté au bloc Enriched, avec une baisse du rappel DNF déjà observée en validation (56,52 % à 36,91 %). Aucun seuil ou paramètre n’a été modifié après ouverture du Test. Sélection de variables et réglages V4 suspendus pour cette approche.

Le [tableau consolidé](comparison_final.csv) et le [notebook 22](../../../notebooks/optimization/22_Comparaison_Finale.ipynb) distinguent la validation historique M, la validation A sur 20 % du Train et le Test A externe. Les écarts Test moins Validation reflètent à la fois le réajustement et un changement d’échantillon. Les cases vides désignent les valeurs indisponibles ou sans objet.

### Indépendance au niveau des inscriptions

| Objectif | Train A | Test A | Index en commun | Athlètes identifiés communs | Courses communes |
|---|---:|---:|---:|---:|---:|
| Temps, finishers avec durée valide | 711 846 | 178 308 | 0 | 71 122 | 587 |
| Statut Finisher ou DNF | 798 462 | 199 767 | 0 | 80 736 | 587 |
| Rang, finishers classés | 712 182 | 178 385 | 0 | 71 158 | 587 |

Les index uniques, les cibles et l’ordre ont été rapprochés des exports A. Fit et Validation couvrent exactement le Train concerné. Même en réunissant les trois objectifs, aucune inscription Test n’apparaît dans un Train. Les effectifs d’athlètes et de compétitions viennent du [diagnostic de compatibilité](../diagnostic_compatibilite.md). La séparation par inscription ne garantit pas l’indépendance par athlète ou par course.

### Préparation et vérification

Le profil utilise Country, Gender et Division. Les deux versions apprennent sur le Train A complet de chaque objectif le mode du pays et le vocabulaire One-Hot. Gender et Division manquants prennent « Non renseigné ». Les modalités inédites laissent leur bloc nul. V3 recalcule la médiane et les échelles du milieu de tranche et, selon l’essai, les fréquences, le carré ou les interactions. Le milieu de tranche n’est pas un âge mesuré. Les listes de variables peuvent donc être plus larges que pour Fit.

Les [objets finaux](../../../models/optimized/final/) sont séparés par objectif. Les trois dossiers contiennent chacun la préparation V2, les transformations V3 et les modèles de leur objectif avec leurs listes ordonnées. Pour prédire, appliquer base.joblib, puis pour V3 construire le bloc avec transformations.joblib et l’ordre des ajouts du plan. Les notebooks 19 à 21 rechargent les objets avant la prédiction Test. Les constantes naïves sont les médianes du Train ou la classe majoritaire. Aucun entraînement de V1 sur A ni prédiction de V1 sur le Test A.

## V1 — Validation historique M

La population et le protocole diffèrent de ceux de la famille A. Les valeurs ci-dessous sont rapportées à titre documentaire uniquement. Il n’existe aucun calcul de gain reliant V1 à V2 ou V3.

| Mesure | Algorithme | Baseline | Enriched |
|---|---|---:|---:|
| MAE en minutes | Forêt | 79,8684 | 79,4866 |
| MAE en minutes | XGBoost | 78,5691 | 78,5556 |
| F1 DNF | Logistique | 0,224566 | 0,224491 |
| F1 DNF | Forêt | 0,219240 | 0,219374 |
| MAE en places | Linéaire | 452,1902 | 452,1904 |
| MAE en places | XGBoost | 452,0041 | 451,1985 |

## V2 et V3 — Comparaisons sur A

Les tableaux indiquent la version pour chaque ligne. Pour la MAE, le gain est la valeur V2 moins la valeur V3. Pour le F1 et le R², le gain est V3 moins V2 multiplié par 100, en points. Les gains comparent le même algorithme sur les mêmes observations. Le delta Test − Validation conserve le signe brut.

### Temps final

[Notebook 19](../../../notebooks/optimization/19_Evaluation_Finale_Regression.ipynb) · [Résultats Test](final_regression_results.csv)

**Temps final · MAE en min**

| Modèle | Validation | Test | Test − Validation | Gain V3 sur V2 en validation | Gain V3 sur V2 sur Test |
|---|---:|---:|---:|---:|---:|
| Naïf | 91,929630 | 91,794476 | -0,135154 | — | — |
| V2 Forêt | 80,437155 | 80,328824 | -0,108331 | — | — |
| V3 Forêt | 79,279927 | 79,127977 | -0,151950 | 1,157228 | 1,200847 |
| V2 XGBoost | 79,474512 | 79,401619 | -0,072892 | — | — |
| V3 XGBoost | 78,870451 | 78,776921 | -0,093530 | 0,604061 | 0,624699 |

| Test | MAE (s) | MSE (s²) | RMSE (s) | R² |
|---|---:|---:|---:|---:|
| Naïf | 5507,67 | 44904528,09 | 6701,08 | -0,00349 |
| V2 Forêt | 4819,73 | 34955110,89 | 5912,28 | 0,21885 |
| V3 Forêt | 4747,68 | 34080871,30 | 5837,88 | 0,23839 |
| V2 XGBoost | 4764,10 | 34117132,00 | 5840,99 | 0,23758 |
| V3 XGBoost | 4726,62 | 33747964,00 | 5809,30 | 0,24583 |

Sur le Test, la médiane du Train donne une MAE de 91,79 minutes. La forêt passe de 80,33 à 79,13 minutes avec le bloc combiné. XGBoost passe de 79,40 à 78,78 minutes avec Enriched et les fréquences. Il gagne 37,48 secondes et atteint un R² de 0,246. Ces améliorations restent modestes pour un pronostic individuel. Pour XGBoost V3, les 5ᵉ et 95ᵉ centiles de l’erreur signée se situent autour de −169 et +149 minutes. Une erreur moyenne signée proche de zéro peut donc masquer des erreurs individuelles importantes.

![Temps final](../../../figures/optimization/final/regression_comparaison.png)

[Diagnostic détaillé](../../../figures/optimization/final/regression_erreurs.png)

### Détection des abandons

[Notebook 20](../../../notebooks/optimization/20_Evaluation_Finale_Classification.ipynb) · [Résultats Test](final_classification_results.csv)

**Détection des abandons · F1 DNF**

| Modèle | Validation | Test | Test − Validation | Gain V3 sur V2 en validation | Gain V3 sur V2 sur Test |
|---|---:|---:|---:|---:|---:|
| Naïf | 0,000000 | 0,000000 | 0,000000 | — | — |
| V2 Logistique | 0,224877 | 0,221993 | -0,002884 | — | — |
| V2 Forêt | 0,217599 | 0,217747 | 0,000147 | — | — |
| V3 Forêt | 0,222678 | 0,219520 | -0,003158 | 0,507886 | 0,177353 |

Les deux dernières colonnes sont en points de F1. Les trois premières sont sur l’échelle 0 à 1.

| Test | Accuracy | Précision DNF | Rappel DNF | Balanced accuracy | AUC DNF | Fausses alertes | DNF manqués |
|---|---:|---:|---:|---:|---:|---:|---:|
| Naïf | 0,89511 | 0,00000 | 0,00000 | 0,50000 | 0,50000 | 0 | 20954 |
| V2 Logistique | 0,59236 | 0,13878 | 0,55445 | 0,57562 | 0,61172 | 72098 | 9336 |
| V2 Forêt | 0,58588 | 0,13578 | 0,54949 | 0,56982 | 0,60561 | 73288 | 9440 |
| V3 Forêt | 0,67227 | 0,14631 | 0,43939 | 0,56948 | 0,60756 | 53722 | 11747 |

Les 20 954 abandons représentent 10,49 % du Test. Prédire toujours Finisher donne 89,51 % d’accuracy mais ne repère aucun abandon. La logistique obtient un F1 DNF de 0,2220 et une AUC de 0,6117. Elle détecte 11 618 abandons, en manque 9 336 et déclenche 72 098 fausses alertes. Seules 13,88 % de ses alertes correspondent à un abandon.

Le rappel de la forêt recule de 56,52 % à 36,91 % en validation et de 54,95 % à 43,94 % sur Test. Sur Test, V3 réduit les fausses alertes de 19 566 mais manque 2 307 abandons de plus. Le F1 gagne 0,177 point tandis que la balanced accuracy baisse de 0,034 point. Les scores pondérés au seuil de 0,5 ne constituent pas des probabilités calibrées.

![Détection des abandons](../../../figures/optimization/final/classification_comparaison.png)

[Diagnostic détaillé](../../../figures/optimization/final/classification_confusion.png)

### Classement général

[Notebook 21](../../../notebooks/optimization/21_Evaluation_Finale_Ranking.ipynb) · [Résultats Test](final_ranking_results.csv)

**Classement général · MAE en places**

| Modèle | Validation | Test | Test − Validation | Gain V3 sur V2 en validation | Gain V3 sur V2 sur Test |
|---|---:|---:|---:|---:|---:|
| Naïf | 490,092539 | 488,400275 | -1,692264 | — | — |
| V2 Linéaire | 451,202698 | 449,328217 | -1,874481 | — | — |
| V3 Linéaire | 451,189453 | 449,324768 | -1,864685 | 0,013245 | 0,003448 |
| V2 XGBoost | 452,954773 | 450,753784 | -2,200989 | — | — |
| V3 XGBoost | 450,499847 | 448,566589 | -1,933258 | 2,454926 | 2,187195 |

| Test | MSE (places²) | RMSE (places) | R² | Spearman | Rangs négatifs | Minimum |
|---|---:|---:|---:|---:|---:|---:|
| Naïf | 354940,05 | 595,77 | -0,02027 | — | 0 | 795,00 |
| V2 Linéaire | 298062,41 | 545,95 | 0,14322 | 0,36392 | 898 | -493,72 |
| V3 Linéaire | 298088,19 | 545,97 | 0,14315 | 0,36357 | 900 | -622,00 |
| V2 XGBoost | 299538,38 | 547,30 | 0,13898 | 0,35796 | 4 | -84,09 |
| V3 XGBoost | 297655,88 | 545,58 | 0,14439 | 0,36391 | 70 | -67,17 |

La médiane du Train, 795, donne une MAE de 488,40 places. XGBoost Fréquences passe de 450,75 à 448,57 places par rapport à V2, soit un gain de 2,19 places. Son R² vaut 0,1444 et son Spearman 0,3639. Il produit 70 rangs négatifs contre 4 en V2. Le minimum atteint −67,17.

La MAE linéaire varie de moins de 0,004 place. Les interactions font passer les rangs négatifs de 898 à 900 et le minimum de −493,72 à −622,00 environ. Les rangs impossibles sont conservés dans les métriques. Une erreur moyenne de plusieurs centaines de places limite la précision individuelle.

![Classement général](../../../figures/optimization/final/ranking_comparaison.png)

[Diagnostic détaillé](../../../figures/optimization/final/ranking_erreurs.png)

## Ce que l’évaluation établit

Les gains de MAE sur Test représentent environ 1,49 % pour la forêt de temps, 0,79 % pour XGBoost temps et 0,49 % pour XGBoost rang. La variation de la régression linéaire de rang reste inférieure à 0,001 %. Les gains de R² en points sont respectivement +1,954, +0,825, +0,541 et −0,007. Le classement illustre la différence entre les indicateurs. Une MAE un peu plus faible peut coexister avec davantage de rangs impossibles. Le F1 de la forêt de classification augmente moins sur Test que sur validation et s’accompagne d’une baisse de rappel sur les deux lots.

**Informations disponibles.** Les nouvelles entrées transforment les trois champs du profil. Un pays plus fréquent dans le Train, un statut professionnel ou une tranche d’âge ne mesurent directement ni la vitesse d’un athlète, ni sa charge d’entraînement, ni sa condition physique. Les données utilisées n’incluent pas les volumes d’entraînement, les performances récentes, la récupération ou des mesures physiologiques.

**Déséquilibre.** Environ neuf partants sur dix du Test de classification terminent. L’accuracy élevée du modèle majoritaire coexiste avec un rappel DNF nul. Même avec pondération équilibrée, moins de 15 % des alertes des trois classifieurs correspondent à un DNF. L’AUC mesure la qualité de l’ordre des scores, sans valider une interprétation en probabilité.

**Contexte du rang.** Le rang dépend des concurrents de l’édition. Dans le Train de classification, le plus grand rang observé chez les finishers varie de 10 à 2 766 selon la compétition. Ce maximum partiel ne donne pas la taille exacte du peloton. Le rang brut et le Spearman global ne décrivent pas à eux seuls l’ordre dans chaque édition.

## Hypothèses et limites

Le manque d’informations sur le niveau individuel et les conditions du parcours pourrait expliquer une partie des erreurs. Les transformations redondantes peuvent aider un arbre à regrouper certaines catégories sans apporter de nouvelle observation sportive. La météo, le parcours, l’entraînement ou des chronos intermédiaires pourraient modifier les résultats. Aucun de ces effets n’a été isolé ici. Le partage d’athlètes et de compétitions entre Train et Test peut également rendre ce bilan plus favorable que sur des courses inédites. Son effet n’est pas quantifié.

Le bilan porte sur un partage unique et sur les populations éligibles. Le temps et le rang supposent une arrivée. La classification couvre uniquement Finisher et DNF. Les scores ne justifient pas une prévision individuelle précise ou une alerte d’abandon fiable. Les trois [perspectives](PERSPECTIVES_AMELIORATION.md) restent au stade de la faisabilité.

## Traçabilité

Les 131 empreintes du manifeste V1 et les 46 empreintes V2 ont été vérifiées. V3 ne disposait pas d’un manifeste complet antérieur. Les 85 fichiers ont donc été relevés avant cette évaluation puis contrôlés après les travaux. Les 30 modèles V3 ont également été rapprochés de leurs paramètres et largeurs enregistrés. Les 11 modèles finaux ont été relus, leurs paramètres et noms de colonnes vérifiés et une prédiction supplémentaire a été vérifiée sur un échantillon de Train. La consolidation relit les CSV, sans recalculer les scores sur Test. Le Test A est désormais consulté. Ne pas le réutiliser pour choisir de nouveaux réglages.