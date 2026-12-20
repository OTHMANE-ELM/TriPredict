# Guide de modélisation — Ironman

**Pour commencer**, décompressez l’archive, installez les dépendances indiquées dans le [README](README.md) et ouvrez Python dans le dossier qui contient `data/`. Choisissez une des trois sections ci-dessous. Chaque exemple fonctionne seul.

Les fichiers sont prêts pour l’entraînement. Les colonnes de X sont décrites dans `feature_names.csv`, dans leur ordre exact. La ligne de position `i` correspond à `y_train.iloc[i]` ou à `y_test.iloc[i]`. Le numéro d’inscription d’origine reste dans l’index de y pour la traçabilité. **Ne triez jamais y séparément et n’ajoutez pas l’index aux entrées.**

## 1. Régression du temps total

Quel temps total, en secondes, peut-on prédire pour un athlète qui termine la course ? La cible `overallTime` est strictement positive. Seuls les finishers avec un temps valide sont inclus.

Dossier de départ `data/processed/regression/baseline/`. La version `enriched/` contient les mêmes 711 846 lignes d’entraînement et 178 308 lignes de test.

```python
from pathlib import Path
import pandas as pd
from scipy.sparse import load_npz

dossier = Path("data/processed/regression/baseline")
X_train = load_npz(dossier / "X_train.npz")
X_test = load_npz(dossier / "X_test.npz")
y_train = pd.read_csv(dossier / "y_train.csv", index_col="index")["overallTime"]
y_test = pd.read_csv(dossier / "y_test.csv", index_col="index")["overallTime"]
```

| Mesure | Interprétation |
|---|---|
| MAE | Erreur absolue moyenne en secondes. Une MAE de 900 secondes correspondrait à 15 minutes. |
| MSE | Moyenne des erreurs au carré en secondes². Elle donne davantage de poids aux grandes erreurs. |
| RMSE | Racine de la MSE, exprimée en secondes. Utile pour repérer l’effet des grandes erreurs. |
| R² | Compare les erreurs au carré à celles d’une prédiction constante égale à la moyenne des cibles évaluées. Un score négatif indique une erreur supérieure à cette référence. |

Pour le bilan, présentez la MAE en minutes en divisant le résultat par 60. Gardez la cible d’origine en secondes.

## 2. Classification des arrivées et des abandons

La cible `finishStatus` vaut **1 pour Finisher et 0 pour DNF**. On distingue les arrivées des abandons parmi les partants retenus. DNS, DQ et NC sont exclus. Le modèle ne couvrira donc ni les non-partants ni toutes les issues d’une inscription.

Dossier de départ `data/processed/classification/baseline/`. Pour l’autre version, remplacez `baseline` par `enriched`.

```python
from pathlib import Path
import pandas as pd
from scipy.sparse import load_npz

dossier = Path("data/processed/classification/baseline")
X_train = load_npz(dossier / "X_train.npz")
X_test = load_npz(dossier / "X_test.npz")
y_train = pd.read_csv(dossier / "y_train.csv", index_col="index")["finishStatus"]
y_test = pd.read_csv(dossier / "y_test.csv", index_col="index")["finishStatus"]
```

| Ensemble | Finisher (1) | DNF (0) | Part de DNF |
|---|---:|---:|---:|
| Train | 713 894 | 84 568 | 10,59 % |
| Test | 178 813 | 20 954 | 10,49 % |

Dans le Train, annoncer toujours une arrivée donnerait **89,41 % d’accuracy et 0 % de rappel DNF**. Pour évaluer les abandons, précisez quelle classe vous mesurez.

| Mesure | À regarder |
|---|---|
| Accuracy | Part totale de prédictions correctes, à lire avec les autres mesures. |
| Precision DNF | Parmi les abandons annoncés, proportion d’abandons réels. |
| Recall DNF | Parmi les abandons réels, proportion repérée. |
| F1-score DNF | Moyenne harmonique de la précision et du rappel DNF. |
| Balanced Accuracy | Moyenne du rappel des DNF et de celui des finishers. |
| ROC-AUC | Capacité du score de risque à ordonner les abandons devant les arrivées. |
| Matrice de confusion | Avec `labels=[0, 1]`, les lignes indiquent les classes réelles et les colonnes les prédictions. La case en haut à droite compte les abandons manqués. |

Dans Scikit-learn, utilisez `pos_label=0` pour la précision, le rappel et le F1 des DNF. Pour la ROC-AUC orientée DNF, utilisez `y_test == 0` comme indicateur et un score croissant avec le risque d’abandon. Si le modèle fournit des probabilités, repérez la colonne de la classe 0 dans `classes_`. Ne donnez pas les classes prédites à la place des scores.

## 3. Régression du classement général

La cible `overallRank` est un rang entier positif. **La première place vaut 1.** Seuls les finishers avec un rang valide sont inclus. Un rang plus faible correspond à une meilleure place.

Dossier de départ `data/processed/ranking/baseline/`. La version `enriched/` garde les 712 182 lignes d’entraînement et les 178 385 lignes de test.

```python
from pathlib import Path
import pandas as pd
from scipy.sparse import load_npz

dossier = Path("data/processed/ranking/baseline")
X_train = load_npz(dossier / "X_train.npz")
X_test = load_npz(dossier / "X_test.npz")
y_train = pd.read_csv(dossier / "y_train.csv", index_col="index")["overallRank"]
y_test = pd.read_csv(dossier / "y_test.csv", index_col="index")["overallRank"]
```

| Mesure | Interprétation |
|---|---|
| MAE | Nombre moyen de places d’écart en valeur absolue. |
| RMSE | Erreur en places, plus sensible aux grands écarts. |
| R² | Qualité de la prédiction numérique par rapport à la moyenne des rangs. |
| Corrélation de Spearman | Accord entre l’ordre des prédictions et l’ordre des rangs observés. Une bonne corrélation peut coexister avec de grandes erreurs en places. |

Une 100ᵉ place sur 150 classés et une 100ᵉ place sur 2 000 ne décrivent pas la même position relative. Le niveau du peloton compte aussi. Une régression individuelle peut produire des places décimales, négatives ou identiques pour plusieurs athlètes. La corrélation globale mélange les compétitions. Elle ne garantit pas un ordre correct au sein d’une course.

## 4. Comparer les deux versions

La version `baseline` encode `Country`, `Gender` et `Division` par One-Hot Encoding. Une modalité inconnue du Train laisse à zéro les indicateurs de la variable concernée. La version `enriched` reprend ces colonnes dans le même ordre et ajoute les cinq suivantes.

| Colonne ajoutée | Calcul et interprétation |
|---|---|
| `Age_mid_standardise` | Milieu de la tranche M ou F fermée, puis centrage et réduction sur les paramètres du Train. Pour M35-39, le milieu vaut 37 avant transformation. Une valeur absente est remplacée par la médiane du Train, 42 pour les trois objectifs. Ce milieu ne donne pas l’âge réel. |
| `Is_professional` | 1 pour MPRO ou FPRO, 0 sinon dans la matrice prête à utiliser. |
| `Is_relay` | 1 pour RELAY, FRELAY ou MRELAY, 0 sinon dans la matrice prête à utiliser. |
| `Age_absent` | 1 si aucune tranche complète n’a permis de calculer le milieu, 0 sinon. |
| `Division_incertaine` | 1 si la division ne correspond ni à une tranche reconnue ni aux codes professionnels ou de relais. Les deux zéros des indicateurs précédents représentent alors une information inconnue. |

Par exemple, MPRO a un âge absent mais une division reconnue. Un libellé ambigu a les deux indicateurs d’absence et d’incertitude à 1.

1. Fixez à l’avance le modèle, ses paramètres, sa graine aléatoire éventuelle et les métriques de comparaison.
2. Chargez successivement les deux dossiers d’un même objectif. Les observations et les cibles sont identiques. Gardez le même ordre et, le cas échéant, les mêmes lignes de validation interne.
3. Ajustez une instance distincte du même modèle sur chaque Train. Changez uniquement les colonnes d’entrée. Conservez les matrices creuses si le modèle les accepte. Évitez de convertir les matrices complètes en tableaux denses.
4. Une fois les choix fixés, évaluez les deux versions sur leurs Test correspondants. Présentez les scores côte à côte et les écarts dans leurs unités. Aucun avantage de la version enrichie n’est établi à ce stade.

## 5. Protocole à respecter

- **Train uniquement pour apprendre.** Le découpage commun 80/20 est déjà fait avec `random_state=42`. Ne le refaites pas, ne mélangez pas les ensembles et n’effectuez pas de validation croisée.
- **Test réservé à l’évaluation finale.** Si le choix d’hyperparamètres l’exige, mettez de côté une seule portion du Train, identique pour les deux versions. Le Test reste fermé. Les matrices livrées utilisent des paramètres de préparation appris sur tout le Train. Cette validation interne sur matrices préparées donne donc une indication pour le réglage du modèle, sans constituer une évaluation indépendante de toute la chaîne.
- **Aucun retraitement des exports.** Ne refaites ni nettoyage, ni encodage, ni standardisation. Ne rééquilibrez jamais le Test. Les objets Joblib servent seulement à préparer de nouvelles inscriptions.
- **Portée des résultats.** Confirmez avec l’équipe que les informations sont disponibles avant le départ. Les entrées sont limitées à trois champs et leurs dérivés. Un athlète ou une compétition peut apparaître des deux côtés du découpage. Une évaluation sur ce seul partage ne garantit pas les mêmes scores sur un autre tirage ou une compétition entièrement nouvelle.
