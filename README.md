# Ironman-ML — Comprendre et prédire les performances en triathlon longue distance

Projet universitaire de Machine Learning réalisé à l’EMSI par une équipe de cinq étudiants. Cette livraison couvre l’analyse exploratoire, le nettoyage et la préparation des données pour trois objectifs. Aucun modèle n’a été entraîné.

**Pour travailler avec les données préparées**, extrayez `Ironman_Data_Processed.zip`, installez l’environnement ci-dessous et ouvrez le [guide de modélisation](GUIDE_MODELISATION.md). Le fichier brut et les notebooks ne sont pas nécessaires pour charger les matrices.

## Trois questions de prédiction

On suppose que la prédiction se fait avant le départ. Ce scénario reste à confirmer avec l’équipe.

| Question | Dossier | Cible et population |
|---|---|---|
| Combien de temps faudra-t-il pour terminer ? | `regression` | `overallTime` en secondes, pour les finishers avec un temps valide. |
| L’athlète terminera-t-il ou abandonnera-t-il ? | `classification` | `finishStatus` parmi les arrivées (Finisher = 1) et les abandons (DNF = 0). |
| Quelle place obtiendra l’athlète ? | `ranking` | `overallRank`, rang général entier des finishers classés. La première place vaut 1. |

Les trois objectifs partagent le même découpage. Une inscription peut entrer dans plusieurs populations, par exemple si elle possède un temps et un rang valides.

## Installation

Depuis la racine du projet ou du dossier décompressé, dans PowerShell avec Python 3.12 installé sur Windows, exécutez les commandes suivantes.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

Dans VS Code, sélectionnez `.venv\Scripts\python.exe` comme interpréteur et noyau. Lancez les exemples du guide depuis le dossier qui contient `data/`. Le projet a été vérifié avec Python 3.12.16, Pandas 3.1.2, NumPy 2.5.5, SciPy 1.18.1, Scikit-learn 1.10.0 et Joblib 1.6.0. Le fichier de dépendances ne fixe pas les versions. Pour relire les objets Joblib, privilégiez les versions vérifiées.

## Contenu du projet et de la livraison

```text
Ironman-ML/
├── data/
│   ├── raw/results.csv
│   ├── intermediate/
│   └── processed/
│       ├── regression/
│       ├── classification/
│       └── ranking/
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_Preprocessing_Regression.ipynb
│   ├── 03_Preprocessing_Classification.ipynb
│   ├── 04_Preprocessing_Ranking.ipynb
│   └── ironman_preparation.py
├── GUIDE_MODELISATION.md
├── README.md
├── requirements.txt
└── SUIVI_MACHINE_LEARNING.md
```

L’archive contient uniquement les 36 exports de `data/processed/`, les deux guides Markdown, `requirements.txt` et le [module de préparation](notebooks/ironman_preparation.py). Chaque objectif comporte deux dossiers, `baseline/` et `enriched/`.

| Notebook du projet complet | Rôle |
|---|---|
| `01_EDA.ipynb` | Explorer les résultats, nettoyer les données, effectuer la séparation commune et constituer les trois populations. |
| `02_Preprocessing_Regression.ipynb` | Étudier les temps en secondes, les valeurs atypiques et préparer les deux versions de régression. |
| `03_Preprocessing_Classification.ipynb` | Encoder les deux statuts, mesurer le déséquilibre et préparer les deux versions de classification. |
| `04_Preprocessing_Ranking.ipynb` | Contrôler les rangs et préparer les deux versions de prédiction du classement. |

Dans le projet complet, les trois derniers notebooks s’exécutent séparément depuis `notebooks/` une fois les CSV intermédiaires disponibles. Leurs sections 16 et 17 créent les variables et les exports. Une réexécution de ces exports remplace les fichiers de l’objectif concerné.

## Source et résultats de l’exploration

Le jeu [Ironman 140.6 Results Dataset 2002–2024 sur Kaggle](https://www.kaggle.com/datasets/miguswong/ironman-140-6-results-dataset-2002-2024) contient **1 096 719 inscriptions et 19 colonnes**. Chaque ligne correspond à une inscription à une course. On y trouve le pays, le genre, la division, le statut final, les temps et rangs par discipline et au général, ainsi que des identifiants et des informations personnelles.

- L’EDA recense 587 compétitions et 529 970 identifiants d’athlètes distincts renseignés. Un athlète peut participer plusieurs fois et 76 217 lignes n’ont pas d’identifiant d’athlète.
- Le vélo et la course à pied sont les disciplines les plus associées au temps total. Leurs corrélations de Spearman avec celui-ci atteignent environ 0,89. Ces temps ne sont pas disponibles avant le départ.
- Parmi 864 283 lignes avec quatre temps positifs, 1 809 présentent un total inférieur à la somme des trois disciplines. Les conventions de chronométrage demandent vérification. On n’a pas retiré ces lignes sur ce seul critère.
- Parmi les finishers, 2 553 n’ont pas de temps total et 2 140 n’ont pas de rang général. Ces absences expliquent une partie des différences d’effectifs entre objectifs.

## Nettoyage et séparation

On a conservé le fichier original et retiré 12 doublons exacts dans une copie. Les quatre durées ont été converties en secondes. Les espaces en bordure des libellés et les variantes de casse vérifiées ont été harmonisés. Les valeurs extrêmes n’ont pas été supprimées automatiquement.

Sur les **1 096 707 lignes** restantes, `train_test_split` a réparti les inscriptions au hasard avec `test_size=0.2` et `random_state=42`, sans stratification. Le Train commun contient 877 365 lignes et le Test 219 342. On a ensuite appliqué les critères propres à chaque objectif séparément des deux côtés, sans imputer les cibles.

Les entrées se limitent aux informations supposées connues avant le départ. Aucun temps, rang, statut final, nom, lien personnel ou identifiant n’entre dans X. L’index d’origine est conservé dans les fichiers de cibles pour vérifier l’alignement.

## Deux versions par objectif

La version **baseline** conserve `Country`, `Gender` et `Division`. Pour chaque objectif, le pays manquant est remplacé par le mode du Train (`United States`). Les genres et divisions absents deviennent `Non renseigné`. L’encodeur One-Hot est ajusté sur le Train. Une catégorie inconnue du Test laisse à zéro les indicateurs correspondants.

La version **enriched** reprend le même bloc et ajoute cinq colonnes issues de la division d’origine.

| Colonne ajoutée | Calcul et interprétation |
|---|---|
| `Age_mid_standardise` | Milieu de la tranche M ou F fermée, puis centrage et réduction sur les paramètres du Train. Pour M35-39, le milieu vaut 37 avant transformation. Une valeur absente est remplacée par la médiane du Train, 42 pour les trois objectifs. Ce milieu ne donne pas l’âge réel. |
| `Is_professional` | 1 pour MPRO ou FPRO, 0 sinon dans la matrice prête à utiliser. |
| `Is_relay` | 1 pour RELAY, FRELAY ou MRELAY, 0 sinon dans la matrice prête à utiliser. |
| `Age_absent` | 1 si aucune tranche complète n’a permis de calculer le milieu, 0 sinon. |
| `Division_incertaine` | 1 si la division ne correspond ni à une tranche reconnue ni aux codes professionnels ou de relais. Les deux zéros des indicateurs précédents représentent alors une information inconnue. |

Par exemple, MPRO a un âge absent mais une division reconnue. Un libellé ambigu a les deux indicateurs d’absence et d’incertitude à 1.

Les bornes et le milieu de tranche présentent des corrélations supérieures à 0,999 sur les trois Train. Seul le milieu est conservé parmi ces trois mesures et standardisé avec les paramètres du Train. Les indicateurs binaires restent à 0 ou 1. Les nouvelles colonnes réexpriment des informations de la division. Leur intérêt prédictif reste à évaluer.

## Dimensions finales et chargement

| Objectif | Lignes Train | Lignes Test | Colonnes baseline | Colonnes enriched |
|---|---:|---:|---:|---:|
| Régression | 711 846 | 178 308 | 603 | 608 |
| Classification | 798 462 | 199 767 | 656 | 661 |
| Classement | 712 182 | 178 385 | 603 | 608 |

Chaque dossier contient deux matrices creuses (`X_train.npz`, `X_test.npz`), deux cibles avec index (`y_train.csv`, `y_test.csv`), la liste ordonnée des colonnes (`feature_names.csv`) et les paramètres ajustés (`preprocessing.joblib`). Les versions ont les mêmes observations et les mêmes cibles pour un objectif donné.

Exemple pour le temps total, depuis la racine du dossier décompressé.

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

Les autres exemples et les métriques sont dans le [guide de modélisation](GUIDE_MODELISATION.md). Chargez les matrices directement, sans refaire les transformations ni la séparation. Gardez le format creux et respectez l’ordre des lignes.

Pour préparer **de nouvelles inscriptions uniquement**, utilisez le module avec le fichier Joblib de la version choisie. Chargez uniquement des fichiers de confiance.

```python
import joblib
from notebooks.ironman_preparation import transformer

parametres = joblib.load(dossier / "preprocessing.joblib")
inscriptions = pd.DataFrame({"Country": ["France"], "Gender": ["Male"], "Division": ["M35-39"]})
X_nouveau = transformer(inscriptions, parametres)
```

## Limites et évaluation

- L’hypothèse avant départ et la disponibilité des trois champs restent à confirmer. Le milieu d’une tranche ne fournit pas un âge individuel. Les catégories ambiguës et certains libellés rares subsistent.
- Le découpage par inscription laisse 90 846 identifiants d’athlètes et les 587 compétitions en commun entre les deux ensembles communs. Un seul partage ne mesure pas la variabilité entre tirages ni la généralisation à des courses inédites.
- La classification exclut DNS, DQ et NC. Les abandons représentent 10,59 % du Train. Il faut mesurer leur détection explicitement.
- Le temps et le rang concernent les finishers ayant une cible valide. La taille et le niveau des pelotons influencent le rang brut.
- Entraînez uniquement sur le Train et réservez le Test à l’évaluation finale. Le projet ne prévoit pas de validation croisée. Les fichiers conservent un index de traçabilité. Évitez de les rapprocher de données nominatives ou de les diffuser publiquement.

Les parties 1 à 17 sont validées. La partie 18 clôt la mission EDA et préparation des données, en attente de validation finale.
