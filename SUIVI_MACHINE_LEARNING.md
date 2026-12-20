# Suivi Machine Learning — Ironman

## État actuel du projet

**Réorganisation et parties 1 à 17 officiellement validées.** L’analyse des identifiants appartient à la partie 3 du [notebook commun](notebooks/01_EDA.ipynb). Le fichier contient 1 096 719 observations et 19 colonnes. Le nettoyage structurel a produit en mémoire `df_clean` (1 096 707 lignes et 19 colonnes). Le CSV et `df` restent intacts. La partie 12 filtre séparément `df_train` et `df_test` pour chaque objectif.

### État de la livraison

**Les parties 1 à 17 sont officiellement validées. La partie 18 est réalisée. La mission EDA et preprocessing est terminée, en attente de validation finale.** L’archive [Ironman_Data_Processed.zip](Ironman_Data_Processed.zip) et le [guide de modélisation](GUIDE_MODELISATION.md) sont disponibles à la racine du projet.

La prédiction avant le départ reste une hypothèse. L’équipe doit confirmer le moment de prédiction et le traitement de DNS, DQ et NC. Seules les informations disponibles au moment choisi pourront servir de variables explicatives.

## Feuille de route définitive

Ce plan de 18 parties remplace toutes les méthodes précédentes. Chaque partie doit être validée avant la suivante.

| Phase | Partie | Travail | État |
|---|---:|---|---|
| 1 · Initialisation et compréhension | 1 | Téléchargement du dataset | Validée |
| 1 | 2 | Initialisation du projet | Validée |
| 1 | 3 | Chargement et compréhension des données, identifiants inclus | Validée |
| 1 | 4 | Dictionnaire des variables et définition des trois cibles | Validée |
| 2 · EDA commune | 5 | Audit de la qualité des données | Validée |
| 2 | 6 | Analyse univariée | Validée |
| 2 | 7 | Analyse bivariée | Validée |
| 2 | 8 | Analyse multivariée | Validée |
| 2 | 9 | Synthèse de l’EDA commune | Validée |
| 3 · Nettoyage et séparation | 10 | Nettoyage structurel commun | Validée |
| 3 | 11 | Séparation Train/Test commune | Validée |
| 3 | 12 | Séparation des trois problématiques | Validée |
| 4 · Preprocessing spécifique | 13 | Preprocessing — Régression | Validée |
| 4 | 14 | Preprocessing — Classification | Validée |
| 4 | 15 | Preprocessing — Classement | Validée |
| 4 | 16 | Feature Engineering | Validée |
| 5 · Livraison | 17 | Validation et export | Validée |
| 5 | 18 | Documentation et livraison | Terminée, validation finale attendue |

## Règle permanente de simplicité pour toutes les prochaines parties

- Adopter le style des TP de quatrième année. Une opération par cellule lorsque cela est pertinent, titres Markdown simples, commentaires courts en français et interprétations fondées sur les résultats affichés.
- Utiliser `df` comme DataFrame principal et privilégier les instructions classiques de Pandas, NumPy, Matplotlib, Seaborn et Scikit-learn. Importer les outils au moment où ils deviennent utiles.
- Éviter les classes, les fonctions personnalisées, les boucles et conditions et contrôles techniques superflus. Garder les vérifications système et le chronométrage hors du notebook.
- Exécuter depuis `notebooks/` avec le noyau de `.venv`. Conserver les données originales, éviter les noms et liens personnels dans les sorties et ajuster les transformations statistiques sur le Train après la séparation.
- Les anciennes consignes relatives à `df_raw`, aux contrôles système et aux numéros de cellules sont conservées uniquement pour l’historique.

## Présentation du projet

À l’EMSI, une équipe de cinq étudiants cherche à comprendre et prédire les performances en triathlon longue distance à partir des résultats Ironman.

## Responsabilité du membre

Assurer l’analyse exploratoire (EDA) et la préparation des données. Documenter les choix pour permettre aux autres membres de réutiliser les données sans fuite d’information.

## Source et emplacement

- [Ironman 140.6 Results Dataset 2002–2024 sur Kaggle](https://www.kaggle.com/datasets/miguswong/ironman-140-6-results-dataset-2002-2024)
- Racine locale `D:\4IIR-1\Machine learning\projet\Ironman-ML`
- Original `data/raw/results.csv` de 237 902 717 octets, déjà téléchargé. Ne jamais le modifier ni le télécharger à nouveau.

## Environnement

Windows, PowerShell, VS Code et Jupyter. Sélectionner le noyau `.venv\Scripts\python.exe` dans VS Code. Python 3.12.16 géré par uv 0.10.9. Git 2.50.1.windows.1 est installé.

## Structure

```text
Ironman-ML/
├── .venv/
├── data/
│   ├── raw/
│   │   ├── .gitkeep
│   │   └── results.csv
│   ├── intermediate/
│   │   ├── regression/       (train.csv, test.csv)
│   │   ├── classification/   (train.csv, test.csv)
│   │   └── ranking/          (train.csv, test.csv)
│   └── processed/         (3 objectifs × 2 versions)
├── notebooks/
│   ├── 01_EDA.ipynb
│   ├── 02_Preprocessing_Regression.ipynb
│   ├── 03_Preprocessing_Classification.ipynb
│   ├── 04_Preprocessing_Ranking.ipynb
│   └── ironman_preparation.py
├── src/.gitkeep
├── figures/.gitkeep
├── requirements.txt
├── README.md
├── GUIDE_MODELISATION.md
├── Ironman_Data_Processed.zip
├── .gitignore
└── SUIVI_MACHINE_LEARNING.md
```

## Colonnes disponibles

Dans l’ordre du CSV, `bib`, `Name`, `athleteLink`, `Country`, `Gender`, `Division`, `divLink`, `divisionRank`, `overallTime`, `overallRank`, `swimTime`, `swimRank`, `bikeTime`, `bikeRank`, `runTime`, `runRank`, `finishStatus`, `raceID`, `athleteID`.

## Méthodologie du cours

- Explorer avec Pandas et produire des statistiques descriptives.
- Mener les analyses univariée, bivariée et multivariée avec Matplotlib et Seaborn.
- Repérer les valeurs manquantes, les doublons et les valeurs atypiques avec l’IQR et le Z-score pour ces dernières.
- Nettoyer et harmoniser les catégories, justifier les imputations et créer des variables (Feature Engineering).
- Appliquer le One-Hot Encoding et StandardScaler selon les besoins. Pour prévenir les fuites de données, ajuster les transformations sur l’entraînement uniquement.

## Partie 3 — Résultats des identifiants

| Identifiant | Valeurs distinctes renseignées | Lignes sans identifiant |
|---|---:|---:|
| athleteID | 529 970 | 76 217 (6,95 %) |
| raceID | 587 | 0 |

Les dix effectifs les plus élevés pour chaque identifiant sont présentés côte à côte. Les deux listes sont indépendantes.

| athleteID | Lignes | raceID | Lignes |
|---:|---:|---:|---:|
| 26470 | 173 | 528 | 3 392 |
| 25533 | 115 | 500 | 3 379 |
| 60641 | 99 | 1871 | 3 360 |
| 32045 | 82 | 464 | 3 275 |
| 70375 | 80 | 412 | 3 268 |
| 67756 | 79 | 482 | 3 244 |
| 70434 | 62 | 479 | 3 226 |
| 31889 | 61 | 260 | 3 203 |
| 60075 | 60 | 332 | 3 171 |
| 82348 | 59 | 471 | 3 132 |

L’identifiant 26470 apparaît 173 fois. Les dix identifiants les plus fréquents apparaissent chacun entre 59 et 173 fois. Ces effectifs comptent des lignes, sans vérifier si chacune correspond à une course différente. Une séparation aléatoire des lignes pourrait donc répartir les résultats d’un même athlète entre le Train et le Test.

## Partie 4 — Dictionnaire des variables et définition des cibles

Le membre a officiellement validé la partie 3. Il prépare l’EDA et les données. Ses quatre collègues se répartissent l’entraînement, l’évaluation et la comparaison des modèles.

- Temps et rang — Régression linéaire, arbre de régression, forêt aléatoire ou gradient boosting envisagés.
- Statut — Régression logistique, KNN, SVM, arbre de décision ou forêt aléatoire envisagés.

Notre équipe étudie trois questions. Combien de temps faudra-t-il pour terminer la course ? L’athlète ira-t-il jusqu’au bout ? Quelle place obtiendra-t-il au classement général ?

### 4.1 Dictionnaire des variables

| Variable | Signification | Type Pandas | Nature statistique | Rôle potentiel |
|---|---|---|---|---|
| `bib` | Numéro de dossard | int64 | Identifiant local | Repérer une inscription dans une course |
| `Name` | Nom de l’athlète | str | Métadonnée personnelle | Identification, hors modèle |
| `athleteLink` | Lien vers la fiche de l’athlète | str | Métadonnée | Retrouver la fiche source |
| `Country` | Pays indiqué pour l’athlète | str | Qualitative nominale | Prédicteur possible |
| `Gender` | Genre renseigné | str | Qualitative nominale | Prédicteur possible |
| `Division` | Catégorie de compétition | str | Qualitative nominale | Comparer les catégories, prédicteur possible |
| `divLink` | Lien associé à la division | str | Métadonnée | Retrouver la page de la catégorie |
| `divisionRank` | Rang dans la division | float64 | Ordinale | Décrire le résultat dans la catégorie |
| `overallTime` | Temps total de course | str | Quantitative continue | Cible de la régression du temps |
| `overallRank` | Place au classement général | float64 | Ordinale | Cible de la prédiction du rang |
| `swimTime` | Durée de natation | str | Quantitative continue | Étudier la performance en natation |
| `swimRank` | Rang en natation | float64 | Ordinale | Décrire la position en natation |
| `bikeTime` | Durée à vélo | str | Quantitative continue | Étudier la performance à vélo |
| `bikeRank` | Rang à vélo | float64 | Ordinale | Décrire la position à vélo |
| `runTime` | Durée de course à pied | str | Quantitative continue | Étudier la performance à pied |
| `runRank` | Rang en course à pied | float64 | Ordinale | Décrire la position à pied |
| `finishStatus` | Statut de participation à l’épreuve | str | Qualitative nominale | Cible de la classification |
| `raceID` | Code de la course | int64 | Identifiant | Regrouper les participants par course |
| `athleteID` | Code de l’athlète | float64 | Identifiant | Repérer les participations d’un même athlète |

Une durée mesure une quantité de temps, même si le CSV la présente sous forme de texte. À l’inverse, un numéro de dossard ou un code numérique sert à reconnaître une inscription, une course ou un athlète. Sa valeur ne mesure aucune performance.

### 4.2 Temps total — `overallTime`

On cherche à estimer la durée totale de l’épreuve pour un athlète qui la termine. C’est une régression car la valeur à prédire est une quantité continue.

Les dix premières durées vont de `8:03:13` à `8:36:05`. Nous les convertirons en secondes pour comparer les temps et mesurer les erreurs dans une même unité. Sans temps final valide, il manque la valeur de référence nécessaire à l’apprentissage.

### 4.3 Statut de fin de course — `finishStatus`

On cherche à prédire si l’athlète termine la compétition.

| Statut | Effectif | Interprétation |
|---|---:|---|
| Finisher | 892 707 | L’athlète a terminé la course. |
| DNF | 105 522 | L’athlète a pris le départ sans terminer. Le motif n’est pas précisé. |
| DNS | 95 203 | L’athlète n’a pas pris le départ. |
| DQ | 3 169 | L’athlète a été disqualifié. Ce statut seul ne dit pas s’il a franchi la ligne d’arrivée. |
| NC | 118 | Signification à confirmer. La [documentation de l’auteur](https://miguswong.github.io/post/webscraping_iroman_results/) ne définit pas ce code. |

Les cinq effectifs couvrent les **1 096 719 participations enregistrées**. Pour étudier la réussite parmi les partants, on propose **1 pour Finisher** et **0 pour Non-finisher (DNF)**. Les DNS ne répondent pas à cette question. L’équipe devra confirmer la population étudiée et le traitement de DNS, DQ et NC avant tout regroupement. Aucun statut n’est recodé ici.

### 4.4 Classement général — `overallRank`

Les dix premières lignes vont du 1er au 10e rang. Le rang est ordinal. Il donne l’ordre d’arrivée, sans indiquer l’écart de temps entre deux athlètes. Une régression peut estimer une position numérique si l’on souhaite mesurer l’erreur en places.

Finir 100e sur 200 ou 100e sur 2 000 n’a pas le même sens. On pourra étudier un rang relatif en précisant quel effectif sert de référence. Le nombre final de classés reste inconnu avant le départ.

### 4.5 Prévention des fuites de données

**Hypothèse à confirmer avec l’équipe** — Nous prédisons avant le départ. Une fuite de données se produit quand le modèle utilise une information indisponible à cet instant. Par exemple, le temps de natation ne sera connu qu’après la première discipline. L’utiliser donnerait une évaluation trop optimiste pour une prédiction avant course.

| Objectif | Cible | Informations possibles avant le départ | Autres résultats à écarter des entrées (fuite) | Identifiants et métadonnées | Exclusion prévue des entrées |
|---|---|---|---|---|---|
| Durée | `overallTime` | Country, Gender, Division, contexte connu | overallRank, finishStatus, divisionRank et résultats des disciplines | bib, raceID, athleteID, Name, athleteLink, divLink | Cible, autres résultats, noms, liens et codes bruts |
| Fin de course | `finishStatus` | Country, Gender, Division, contexte connu | overallTime, overallRank, divisionRank et résultats des disciplines | bib, raceID, athleteID, Name, athleteLink, divLink | Cible, autres résultats, noms, liens et codes bruts |
| Place | `overallRank` | Country, Gender, Division, contexte connu | overallTime, finishStatus, divisionRank et résultats des disciplines | bib, raceID, athleteID, Name, athleteLink, divLink | Cible, autres résultats, noms, liens et codes bruts |

Les résultats des disciplines regroupent `swimTime`, `swimRank`, `bikeTime`, `bikeRank`, `runTime` et `runRank`. Chaque cible reste la sortie du modèle correspondant. On vérifiera que les informations sur l’athlète et la compétition sont réellement disponibles avant la course.

### EDA commune et nettoyage structurel

Les parties 5 à 9 décriront les données de `df`. Si une analyse nécessite des durées numériques, on utilisera des valeurs temporaires sans modifier `df`.

| Étape | Travail prévu |
|---|---|
| Audit | Examiner les valeurs manquantes, les doublons et les incohérences. Repérer les valeurs aberrantes avec l’IQR ou le Z-score lorsque la distribution et la nature de la variable s’y prêtent. |
| Analyse univariée | Décrire chaque variable avec des statistiques, des histogrammes, des boîtes à moustaches (boxplots) ou des diagrammes en barres (barplots). |
| Analyse bivariée | Étudier deux variables à la fois, par exemple avec un nuage de points (scatterplot). |
| Analyse multivariée | Étudier plusieurs variables ensemble et examiner la matrice de corrélation des mesures pertinentes. |
| Synthèse | Résumer les résultats communs et les points à traiter pour chaque cible. |

En partie 10, on pourra supprimer les doublons exacts vérifiés, harmoniser les formats et les catégories selon des règles fixes, corriger les incohérences justifiées et convertir les durées en secondes. On conservera les statuts DNF, DNS, DQ et NC dans les données communes.

### Organisation des trois préparations

En partie 11, on utilisera `train_test_split` avec `test_size=0.2` et `random_state=42` pour répartir les lignes de manière reproductible entre le Train (80 %) et le Test (20 %). Des participations d’un même athlète ou d’une même compétition pourront apparaître dans les deux ensembles.

La partie 12 applique les critères propres à chaque cible sur la répartition commune. Les trois notebooks spécifiques présentent les préparations prévues aux parties 13 à 15.

### Fichiers pour l’équipe

Utiliser les matrices creuses et les cibles de `data/processed/` selon les instructions de la partie 17. Les fichiers `train.csv` et `test.csv` des dossiers intermédiaires servent à reproduire les exports.

## Vérification de la réorganisation

- Avant modification, les 53 cellules dont 27 Python et les résultats enregistrés correspondaient au suivi. L’ancien exemple de séparation était en Markdown. Aucun export dans data/processed.
- Dans `notebooks/01_EDA.ipynb`, les anciennes cellules 42 à 51 sont devenues les cellules 30 à 39. Les sections 3.7 et 3.8 portent sur les identifiants et les participations. Le bilan 3.9 précède la partie 4 (cellules 40 à 50). Les anciennes cellules 41, 52 et 53 consacrées au protocole ont été retirées. Les titres et les indications de méthode ont été actualisés.
- Les 50 cellules finales comprennent 27 cellules Python et 23 Markdown. Validation nbformat et exécution complète avec nbclient depuis notebooks/ sous .venv. Les 27 instructions Python et leurs résultats textuels sont identiques aux précédents. Aucun ensemble Train ou Test créé. Les avertissements ZeroMQ et TCP déjà documentés restent non bloquants.
- Empreinte SHA-256 du CSV identique avant et après exécution, `EC01E85F5DE206E9E9FC00C583E7E51B00656BB96A40F28A7998143A08EFD78F`. Seuls le notebook, README.md et SUIVI_MACHINE_LEARNING.md ont changé.

## Partie 5 — Audit de la qualité des données

La réorganisation est validée. Cet audit descriptif utilise le fichier entier. Les valeurs absentes correspondent à celles reconnues par Pandas à la lecture, qui ne distingue plus un champ vide du CSV d’une autre valeur interprétée comme manquante.

### 5.1. Valeurs manquantes par colonne, en nombre et en %

~~~text
Nombre  Pourcentage
runRank       207807      18.9481
runTime       207008      18.8752
overallTime   205807      18.7657
divisionRank  201023      18.3295
overallRank   198946      18.1401
bikeRank      161745      14.7481
bikeTime      160922      14.6730
swimRank      150011      13.6782
swimTime      149149      13.5996
athleteLink    76217       6.9495
athleteID      76217       6.9495
divLink        27380       2.4965
Gender           266       0.0243
Name             206       0.0188
Division          40       0.0036
Country            2       0.0002
bib                0       0.0000
finishStatus       0       0.0000
raceID             0       0.0000
~~~

Les colonnes `bib`, `raceID` et `finishStatus` sont complètes. Les plus touchées sont `runRank` (18,95 %) et `runTime` (18,88 %). Aucune colonne n’est presque vide.

Il manque 205 807 temps totaux et 198 946 rangs généraux. Les lignes concernées ne donnent pas directement la cible pour la régression ou le classement. Le statut reste disponible pour la classification, même quand un temps manque.

### 5.2. Valeurs manquantes selon le statut de participation

**5.2 — Absences par statut**

~~~text
overallTime  overallRank  swimTime  bikeTime  runTime
finishStatus                                                       
DNF                105341        98931     28132     57156   103954
DNS                 94936        94906     94952     94929    94954
DQ                   2859         2851      2823      2821     2867
Finisher             2553         2140     23232      6016     5233
NC                    118          118        10         0        0
~~~

**Pourcentages par statut**

~~~text
overallTime  overallRank  swimTime  bikeTime  runTime
finishStatus                                                       
DNF                99.828       93.754    26.660    54.165   98.514
DNS                99.720       99.688    99.736    99.712   99.738
DQ                 90.218       89.965    89.082    89.019   90.470
Finisher            0.286        0.240     2.602     0.674    0.586
NC                100.000      100.000     8.475     0.000    0.000
~~~

Chez les DNF, il manque 26,66 % des temps de natation et 98,51 % des temps à pied. Un athlète peut terminer la première discipline puis abandonner. L’absence de temps total est donc souvent explicable.

Chez les DNS, 94 936 lignes sur 95 203 n’ont pas de temps total. Les 267 autres méritent une vérification. Les 118 NC ont un temps de vélo et de course à pied, mais aucun temps total. Ces profils justifient de garder les statuts séparés pendant l’audit.

### 5.3. Détection des doublons

`duplicated()` compare les 19 colonnes. Il compte les répétitions après la première occurrence.

On trouve **12 répétitions exactes** (environ 0,0011 %). Les exemples montrent des paires DNS dans la course 184. Les colonnes affichées sont limitées pour préserver la confidentialité.

Les dossards vont de 1 à 967 314. Aucun n’est nul ou négatif. Les très grands numéros sont à vérifier auprès de la source. Les 52 couples course–dossard répétés apparaissent chacun deux fois, avec des dossards de 81 à 2 774. Le maximum inhabituel du fichier ne fait donc pas partie de ces couples.

On compte aussi **1 200 répétitions** du couple course–athlète après la première occurrence, parmi les identifiants renseignés. Elles peuvent signaler plusieurs inscriptions ou un problème d’identifiant. Ces critères peuvent se recouper. Participer à des compétitions différentes reste normal.

### 5.4. Vérification des variables catégorielles

On retrouve les cinq statuts de la partie 4. Les deux modalités renseignées de `Gender` sont Male et Female. Les 681 libellés de `Country` ne représentent pas nécessairement 681 pays distincts.

Parmi les textes lus, on ne trouve ni chaîne blanche ni espace aux extrémités. Pandas peut déjà avoir lu des champs vides comme des valeurs manquantes. On observe des variantes de casse (`United States` et `UNITED STATES`, `RELAY` et `Relay`).

`Unknown` apparaît 44 215 fois dans `Country`, en plus des deux valeurs manquantes. Le code `98059` et la division `M?????` sont à vérifier. On compte 252 libellés de pays et 32 divisions observés une seule fois. La rareté seule ne suffit pas pour corriger une catégorie.

### 5.5. Vérification des formats des durées

On remplace les chiffres par des 9 uniquement pour afficher la forme des textes. Par exemple, `8:03:13` donne `9:99:99`.

**Formes des durées (chaque chiffre est représenté par 9)**

~~~text
overallTime
~~~
~~~text
overallTime
99:99:99    827514
NaN         205807
9:99:99      63398
Name: count, dtype: int64
swimTime
~~~
~~~text
swimTime
9:99:99     847832
NaN         149149
99:99        99274
9:99           462
99:99:99         2
Name: count, dtype: int64
bikeTime
~~~
~~~text
bikeTime
9:99:99     935695
NaN         160922
99:99:99       102
Name: count, dtype: int64
runTime
~~~
~~~text
runTime
9:99:99     887844
NaN         207008
99:99:99      1867
Name: count, dtype: int64
~~~

Le format long est H:MM:SS ou HH:MM:SS. Seule la natation présente aussi le format M:SS ou MM:SS (99 736 lignes). Sur la première ligne, lire `48:19` comme 48 heures dépasserait le total de `8:03:13`. Avec 48 minutes et 19 secondes, les trois disciplines totalisent `7:59:10`, ce qui laisse 4 minutes et 3 secondes pour les transitions. On retient cette lecture pour le format court.

On convertit uniquement des séries temporaires. `errors="coerce"` permet de repérer un texte illisible en comparant le résultat avec la valeur initiale.

**Conversion temporaire**

~~~text
Absentes au départ  Échecs de conversion  Durées positives
overallTime              205807                     0            890912
swimTime                 149149                     0            947570
bikeTime                 160922                     0            935797
runTime                  207008                     0            889711
~~~

Aucun texte renseigné n’a échoué à la conversion. Les valeurs absentes dans les séries temporaires étaient déjà manquantes dans `df`. La conversion définitive attendra la partie 10.

### 5.6. Détection des valeurs aberrantes

Une durée atypique est éloignée des autres. Elle peut correspondre à une performance réelle. Ici, une durée exploitable est une durée lisible et strictement positive. Ce critère ne garantit pas sa validité sportive.

#### Méthode IQR

Q1 et Q3 sont les premier et troisième quartiles. L’écart interquartile vaut **IQR = Q3 − Q1**. On signale les durées sous **Q1 − 1,5 × IQR** ou au-dessus de **Q3 + 1,5 × IQR**.

**Quartiles et bornes IQR en secondes**

~~~text
Q1       Q3     IQR  Borne basse  Borne haute
overallTime  40530.0  50295.0  9765.0      25882.5      64942.5
swimTime      4031.0   5196.0  1165.0       2283.5       6943.5
bikeTime     20365.0  24883.0  4518.0      13588.0      31660.0
runTime      14818.0  19783.0  4965.0       7370.5      27230.5
~~~

**Résultats IQR par durée**

~~~text
Valides  Sous la borne  Au-dessus  Nombre  Pourcentage
overallTime   890912             77          6      83        0.009
swimTime      947570          10792      21905   32697        3.451
bikeTime      935797           1080       3744    4824        0.515
runTime       889711              5       4725    4730        0.532
~~~

Les bornes sont en secondes. La natation présente la plus grande proportion de durées signalées (3,451 %). Pour le temps total, 77 durées se situent sous la borne basse et 6 au-dessus de la borne haute. On ne peut pas conclure à une erreur sur ce seul critère.

Les boîtes représentent la moitié centrale des durées. Les points au-delà des moustaches sont masqués pour garder le graphique lisible. Ils restent dans les calculs.

#### Méthode du Z-score

**Z = (durée − moyenne) / écart-type**. On signale les temps totaux à plus de trois écarts-types de la moyenne, soit |Z| > 3.

Le Z-score signale 58 temps totaux sur 890 912 (0,007 %). Les 58 figurent parmi les 83 repérés par l’IQR. Les 25 autres sont propres à l’IQR. Si la distribution est asymétrique, la moyenne et l’écart-type peuvent être influencés par la queue la plus longue. Le seuil symétrique de 3 devient alors moins facile à interpréter.

Ces seuils servent uniquement à décrire le fichier. Tout seuil de traitement devra être recalculé sur le Train.

### 5.7. Cohérence des données

Parmi les 892 707 finishers, 2 553 n’ont pas de temps total et 2 140 n’ont pas de classement général. Ces deux groupes peuvent se recouper. On vérifiera chaque cible séparément.

Toutes les durées converties sont positives. Les cinq classements renseignés contiennent uniquement des rangs entiers positifs, même si Pandas les stocke en `float64`.

Sur 864 283 lignes avec quatre temps positifs, **1 809 (0,209 %)** ont un total inférieur à la somme des trois disciplines. Lorsque les temps couvrent la même épreuve et les mêmes segments, le total inclut généralement aussi les transitions. Il faudra vérifier les règles de chronométrage et les données de la course avant de conclure.

### 5.8. Conclusion de l’audit

Les effectifs peuvent se recouper. Pour les doublons, on compte les lignes après la première occurrence.

| Point à vérifier | Colonnes | Lignes | Interprétation | Suite envisageable |
|---|---|---:|---|---|
| Temps total absent | overallTime | 205 807 dont 2 553 finishers | Souvent lié au statut | Vérifier la source puis définir l’éligibilité à la régression |
| Rang absent | overallRank | 198 946 dont 2 140 finishers | Cible indisponible | Vérifier l’éligibilité au classement |
| DNS avec temps total | finishStatus, overallTime | 267 | Statut à confronter au résultat | Contrôler les résultats officiels |
| Répétitions exactes | 19 colonnes | 12 | Copies possibles | Confirmer avant suppression en partie 10 |
| Inscriptions répétées | raceID, bib | 52 | Dossard partagé dans une course | Comparer les inscriptions |
| Identifiant répété dans la course | raceID, athleteID | 1 200 | Attribution à vérifier | Vérifier les clés renseignées |
| Pays inconnu | Country | 44 215 | Libellé Unknown | Définir une règle explicite |
| Casse variable | Division | 218 | 208 RELAY et 10 Relay | Vérifier l’équivalence avant harmonisation |
| Désaccord genre et division (section 8.4) | Gender, Division | 1 933 sur 945 500 inscriptions de 12 divisions | Le préfixe et le genre diffèrent | Vérifier la source sans attribuer automatiquement la priorité à un champ |
| Total inférieur aux disciplines | Quatre durées | 1 809 | Chronométrage à vérifier | Comparer les conventions par course |
| Temps total atypique | overallTime | 83 par IQR, 58 par Z-score | Performance possible | Recalculer les seuils sur le Train si nécessaire |

Le statut aide à comprendre pourquoi un temps manque. On gardera notamment les DNF pour l’étude de la classification. En partie 10, on pourra corriger les problèmes de structure confirmés et convertir les durées selon des règles fixes.

Après la séparation de la partie 11, les imputations des variables explicatives, les seuils statistiques, l’encodage appris et la mise à l’échelle seront ajustés sur le Train uniquement. On n’imputera aucune cible. Cet audit n’a modifié aucune observation.

### Vérifications et limites

- Fichiers modifiés — `notebooks/01_EDA.ipynb` et `SUIVI_MACHINE_LEARNING.md`. Les 50 premières cellules sont conservées. Le notebook contient 107 cellules, dont 69 cellules Python et 38 Markdown.
- Exécution avec nbclient et le Python de .venv. Format validé avec nbformat. Vérifications hors notebook sur les types, les noms de colonnes et les empreintes ligne par ligne, index compris, avant et après l’audit. Dimensions inchangées (1 096 719 × 19). Empreinte SHA-256 du CSV identique à celle de la réorganisation.
- Deux figures intégrées au notebook. Les barres horizontales comparent les pourcentages manquants des 19 colonnes. Les quatre boxplots en minutes masquent uniquement les points extrêmes à l’affichage. Aucune donnée exportée.
- Difficultés rencontrées — formats mixtes en natation, identifiants absents, libellés atypiques et avertissements habituels de Jupyter sous Windows (ZeroMQ et TCP local). Les calculs ont abouti sans transformation du tableau principal.

## Partie 6 — Analyse univariée

Le membre a validé l’audit de la partie 5. Les résultats portent sur les participations enregistrées. Les calculs de durée et de rang utilisent les valeurs renseignées de chaque colonne. Les fréquences de genre et de statut incluent toutes les lignes.

### 6.1. Analyse des durées

~~~text
                      count     mean      std     min      25%      50%  \
Total (h)          890912.0  12.6504   1.8592  6.1494  11.2583  12.5417   
Natation (min)     947570.0  77.6301  16.9557  2.7667  67.1833  76.1833   
Vélo (h)           935797.0   6.3222   0.8914  1.7839   5.6569   6.2300   
Course à pied (h)  889711.0   4.8581   1.0271  1.0594   4.1161   4.7400   

                       75%        max  Variance  Asymétrie  
Total (h)          13.9708    23.5500    3.4566     0.1669  
Natation (min)     86.6000  1375.4000  287.4973     1.5891  
Vélo (h)            6.9119    15.7903    0.7946     0.3970  
Course à pied (h)   5.4953    20.4722    1.0550     1.4575  
~~~

La variance s’exprime en h², sauf pour la natation où elle s’exprime en min². L’écart-type garde l’unité de la durée. Une asymétrie positive indique une distribution étirée vers les grandes valeurs.

**Lecture des boxplots de la partie 5.** Le trait dans la boîte marque la médiane. Les bords correspondent à Q1 et Q3 et délimitent les 50 % centraux. Pour le temps total, la boîte couvre environ 2 h 43 min. Les boîtes de l’audit sont toutes en minutes. Ici, on lit les heures en décimal, donc 6,5 h signifie 6 h 30 min.

Le sommet est proche de 12 h. La moitié centrale des temps se situe entre 11,26 et 13,97 h. La distribution est assez équilibrée, avec une légère asymétrie à droite (0,17). Les extrêmes de 6,15 et 23,55 h sont loin du centre.

Le maximum dépasse 1 300 minutes. Pour mieux voir les temps les plus fréquents, on garde la série complète et on resserre l’axe horizontal. Les classes du zoom ont une largeur de deux minutes.

Le pic se situe autour de 75 minutes. La moitié centrale va de 67,18 à 86,60 minutes. La distribution s’étire à droite (asymétrie de 1,59). Le maximum de 1 375,4 minutes est très éloigné de la médiane de 76,18 minutes. Ce temps demande une vérification avant toute décision.

Les durées se concentrent autour de 6 h. La moitié centrale va de 5,66 à 6,91 h et l’écart-type est de 0,89 h. La queue est plus longue vers les temps élevés (asymétrie de 0,40). Les valeurs de 1,78 et 15,79 h sont éloignées de la zone centrale.

Le pic est proche de 4,5 h. La moitié des temps se situe entre 4,12 et 5,50 h, avec une médiane de 4,74 h. Les grandes durées, jusqu’à 20,47 h, étirent la distribution vers la droite (asymétrie de 1,46). L’écart-type est de 1,03 h.

### 6.2. Analyse des classements

Le rang est ordinal. La première place est la meilleure et deux places consécutives ne correspondent pas à un écart de temps fixe. On reprend les cinq colonnes de classement regroupées dans `rangs` pendant l’audit.

~~~text
                 count    mean     std  min    25%    50%     75%     max
divisionRank  895696.0   98.98  117.25  1.0   24.0   67.0   142.0  2339.0
overallRank   897773.0  884.23  594.84  1.0  386.0  801.0  1302.0  2766.0
swimRank      946708.0  951.14  636.81  1.0  418.0  864.0  1402.0  2923.0
bikeRank      934974.0  923.60  619.66  1.0  405.0  837.0  1361.0  2864.0
runRank       888912.0  879.13  591.20  1.0  384.0  796.0  1295.0  2767.0
~~~

La médiane vaut 864 en natation, 837 à vélo et 796 en course à pied. Le nombre de rangs renseignés varie selon la discipline. Ces médianes résument chacune un ensemble différent de résultats.

Les premiers rangs sont les plus fréquents. Les effectifs diminuent progressivement, surtout au-delà du 1 000e rang. Une course de 500 participants ne peut pas produire de 1 000e place. Les plus grands rangs ne sont donc possibles que dans les grandes compétitions.

La distribution est très concentrée sur les petits rangs. La médiane est de 67 et les trois quarts des rangs sont inférieurs ou égaux à 142, malgré un maximum de 2 339. La taille des divisions varie. Une même place ne traduit donc pas toujours le même niveau relatif d’une épreuve à l’autre.

### 6.3. Analyse des variables qualitatives

Les fréquences sont calculées sur toutes les lignes, y compris celles dont la catégorie manque.

#### A. Genre (`Gender`)

~~~text
Gender
Male      889225
Female    207228
NaN          266
Name: count, dtype: int64
~~~

~~~text
Gender
Male      81.0805
Female    18.8953
NaN        0.0243
Name: proportion, dtype: float64
~~~

Les participations sont majoritairement enregistrées sous Male (889 225, soit 81,08 %), puis Female (207 228, soit 18,90 %). Les 266 valeurs manquantes représentent 0,0243 %. Les étiquettes du graphique permettent de lire ce petit effectif sans ajouter un diagramme circulaire.

#### B. Pays (`Country`)

~~~text
Country
United States     369417
United Kingdom     95366
Germany            66062
Australia          60517
Unknown            44215
France             43849
Canada             40777
Spain              27637
Brazil             26074
Sweden             23024
Name: count, dtype: int64
~~~

United States arrive en tête avec 369 417 lignes, devant United Kingdom (95 366) et Germany (66 062). Le libellé Unknown occupe la cinquième place avec 44 215 lignes. Il est distinct des deux valeurs manquantes. Les variantes repérées dans l’audit expliquent pourquoi les 681 libellés ne correspondent pas forcément à 681 pays.

#### C. Divisions (`Division`)

~~~text
Division
M40-44    176419
M35-39    154891
M45-49    146198
M30-34    121919
M50-54    101959
M25-29     66923
M55-59     49929
F40-44     38088
F35-39     34576
F30-34     31687
F45-49     31640
F50-54     22272
M60-64     21682
M18-24     21264
F25-29     18928
Name: count, dtype: int64
~~~

M40-44 domine avec 176 419 participations, suivie de M35-39 (154 891) et M45-49 (146 198). F40-44 est la première division féminine du tableau avec 38 088 lignes. On conserve les 95 libellés observés et les 40 valeurs manquantes.

#### D. Statut final (`finishStatus`)

~~~text
              Effectif  Fréquence (%)
finishStatus                         
Finisher        892707        81.3980
DNF             105522         9.6216
DNS              95203         8.6807
DQ                3169         0.2890
NC                 118         0.0108
~~~

Finisher représente plus de quatre lignes sur cinq. DNF et DNS sont moins fréquents et les barres de DQ et NC sont presque invisibles à cette échelle. Les effectifs affichés au-dessus des barres précisent leur poids.

### 6.4. Synthèse des variables cibles

**Régression — `overallTime`**  
Sur 890 912 temps renseignés, la moyenne est de 12,65 h et la médiane de 12,54 h (12 h 32 min 30 s). L’écart-type atteint 1,86 h. La distribution présente une légère asymétrie à droite. L’audit compte 205 807 temps manquants, 83 temps atypiques selon l’IQR et 58 selon le Z-score. Ces 58 temps figurent déjà parmi les 83.

**Classification — `finishStatus`**  
Finisher (81,398 %) domine devant DNF (9,622 %), DNS (8,681 %), DQ (0,289 %) et NC (0,011 %). Sur ces cinq statuts, prédire systématiquement Finisher donnerait environ 81,4 % de réponses correctes sans jamais reconnaître les quatre autres statuts. Il faudra donc examiner les résultats par classe. La définition des classes reste à confirmer, notamment pour DNS, DQ et NC.

**Classement — `overallRank`**  
Parmi les 897 773 rangs disponibles, la médiane est de 801 et la moitié centrale va de 386 à 1 302. Les grands rangs sont moins fréquents et dépendent du nombre de participants. Il manque 198 946 rangs. Les valeurs présentes ne permettent pas à elles seules de comparer des courses de tailles différentes.

### 6.5. Conclusion

| Variable | Nature statistique | Méthode | Observation principale | Piste pour la préparation |
|---|---|---|---|---|
| overallTime | Quantitative continue | Histogramme et quartiles | Médiane de 12,54 h | Vérifier les temps éligibles à la régression |
| swimTime | Quantitative continue | Histogramme et zoom | Maximum de 1 375,4 min | Vérifier les temps extrêmes à la source |
| bikeTime | Quantitative continue | Histogramme et écart-type | Écart-type de 0,89 h | Contrôler les extrêmes avant toute correction |
| runTime | Quantitative continue | Histogramme et asymétrie | Queue à droite marquée | Garder les temps longs tant qu’ils restent plausibles |
| overallRank | Ordinale | Histogramme et quartiles | Médiane de 801 | Tenir compte de la taille des courses |
| divisionRank | Ordinale | Histogramme et quartiles | 75 % des rangs au plus égaux à 142 | Vérifier le périmètre de chaque division |
| swimRank, bikeRank, runRank | Ordinales | Statistiques par colonne | Effectifs renseignés différents | Vérifier la disponibilité de chaque rang |
| Gender | Qualitative nominale | Fréquences et barres | 266 valeurs absentes | Définir plus tard une règle pour ces absences |
| Country | Qualitative nominale | Effectifs et barres | 681 libellés | Vérifier les variantes avant harmonisation |
| Division | Qualitative nominale | Effectifs et barres | M40-44 en tête | Vérifier les libellés rares |
| finishStatus | Qualitative nominale | Fréquences et barres | Finisher majoritaire | Confirmer les classes avant de mesurer leur déséquilibre |

Les durées de natation et de course à pied présentent une queue à droite marquée. Les rangs sont surtout concentrés sur les premières places et les statuts sont très inégalement représentés.

Ces constats décrivent le fichier complet. Ils ne fixent aucun seuil de traitement. Les corrections structurelles attendront la partie 10. Après la séparation de la partie 11, les paramètres statistiques seront appris uniquement sur le Train.

### Graphiques et vérifications

- Les six histogrammes complets couvrent les quatre durées et les deux rangs demandés. Un détail supplémentaire de la natation montre les 0 à 150 minutes. Les quatre diagrammes en barres présentent le genre, les dix premiers libellés de pays, les quinze premières divisions et les cinq statuts. Les boxplots de la partie 5 restent la référence pour les quartiles.
- Le maximum en natation étire l’axe horizontal. Le zoom conserve les données et utilise des classes de deux minutes. Les effectifs de genre sont plus lisibles avec des étiquettes sur les barres qu’avec un secteur presque invisible pour les données manquantes.
- Fichiers modifiés — `notebooks/01_EDA.ipynb` et `SUIVI_MACHINE_LEARNING.md`. Les 107 premières cellules sont conservées. Le notebook comprend 145 cellules dont 91 de code. Les 11 graphiques de la partie 6 sont intégrés au notebook.
- Exécution complète dans .venv avec nbclient depuis notebooks/. Validation du format avec nbformat. Les avertissements habituels de ZeroMQ et TCP sous Windows n’ont pas empêché l’exécution. Les vérifications hors notebook confirment les dimensions (1 096 719 × 19), les types, les noms des colonnes et les empreintes de toutes les lignes de df, index compris, avant et après cette partie. Empreinte SHA-256 du CSV identique à celle de la réorganisation.
- Aucune préparation définitive, séparation ou modélisation. La partie 6 a ensuite été officiellement validée.

## Partie 7 — Analyse bivariée

L’équipe a validé la partie 6. Chaque effectif compte des participations. Les tableaux ci-dessous reproduisent les résultats du notebook. Les temps totaux sont exprimés en heures.

### 7.1. Relations quantitatives chez les finishers, sur toutes les paires renseignées

Les quatre coefficients sont positifs. Pour le temps total, la liaison linéaire est plus nette avec le vélo (0,8865) et la course à pied (0,8337) qu’avec la natation (0,5771). Les effectifs diffèrent car chaque paire a ses propres valeurs manquantes.

#### B. Corrélation de Spearman

Spearman compare l’ordre des valeurs. Il mesure une relation monotone, où une variable tend à augmenter ou à diminuer quand l’autre augmente. C’est utile pour le classement général, une variable ordinale pour laquelle une petite valeur indique une meilleure place.

~~~text
Effectif  Pearson  Spearman
Natation et total         868724   0.5771    0.6100
Vélo et total             886036   0.8865    0.8933
Course à pied et total    887304   0.8337    0.8942
Total et rang             890154   0.7454    0.7697
~~~

Avec Spearman, la course à pied (0,8942) et le vélo (0,8933) sont presque à égalité. L’écart entre les deux méthodes est plus marqué pour la course à pied. Les valeurs éloignées du nuage principal peuvent influencer Pearson davantage que Spearman. Pour le rang général, les deux coefficients indiquent que les temps plus longs vont généralement avec des places moins favorables.

#### C. Nuages de points

Pour rendre les graphiques lisibles, on affiche 10 000 participations par paire. La graine 42 permet de retrouver le même échantillon. Les calculs précédents utilisent tous les couples disponibles.

Le nuage monte mais reste dispersé. Autour de 80 minutes de natation, on observe des temps totaux très différents. Quelques temps de natation très courts s’écartent du groupe principal.

Les points forment une bande ascendante assez étroite. Dans l’échantillon, les temps de vélo proches de 5 heures correspondent souvent à un total voisin de 10 heures. Vers 7 heures de vélo, le total se situe souvent autour de 14 heures.

La plupart des points suivent une tendance croissante nette. Une petite série de points est décalée sur la droite, avec des temps à pied proches de la durée totale. Ces observations méritent une vérification, sans correction à ce stade.

Les trois disciplines font partie du temps total. Cette construction explique une partie des corrélations. On ne peut pas en déduire quelle discipline cause le plus grand gain de performance.

Les meilleurs temps sont concentrés près des premières places. Pour un même temps, par exemple 14 heures, les rangs sont très dispersés. Le nombre et les performances des autres participants varient selon la course.

### 7.2. Analyse qualitative / quantitative

Les temps sont en heures. On garde les finishers dont la mesure et la catégorie étudiées sont renseignées. Les tableaux et les boîtes utilisent toutes les observations éligibles. Les points isolés sont masqués sur les boîtes pour faciliter la lecture.

#### A. Genre et temps total

~~~text
count    mean  median    std
Gender                               
Female  164967  13.342  13.346  1.803
Male    724991  12.493  12.364  1.835
~~~

La comparaison porte sur 889 958 participations. Le temps médian est de 12,364 h pour Male et de 13,346 h pour Female, soit environ 59 minutes d’écart. Les boîtes se recouvrent et les écarts-types sont proches de 1,8 h. L’âge, les divisions et les compétitions représentées peuvent contribuer à cet écart.

#### B. Division et temps total

On choisit les 15 divisions les plus fréquentes parmi les finishers avec un temps renseigné.

~~~text
count    mean  median
Division                        
M40-44    145546  12.431  12.271
M35-39    129548  12.238  12.028
M45-49    118189  12.655  12.530
M30-34    103851  12.139  11.918
M50-54     80881  12.979  12.885
M25-29     57478  12.207  11.997
M55-59     38200  13.373  13.349
F40-44     30803  13.451  13.416
F35-39     28261  13.257  13.201
F30-34     26623  13.096  12.981
F45-49     24800  13.656  13.647
M18-24     18024  12.483  12.344
F50-54     16809  13.956  13.978
F25-29     16069  13.050  12.924
M60-64     15490  13.817  13.855
~~~

Ces 15 divisions regroupent 850 572 participations. La division la plus représentée, M40-44, compte 145 546 temps et sa médiane est de 12,271 h. Les médianes vont de 11,918 h en M30-34 à 13,978 h en F50-54. Les boîtes se recouvrent largement. Les libellés restent ceux du fichier.

#### C. Pays et temps total

On écarte temporairement le libellé Unknown. Le regroupement ignore les pays manquants. Les dix premiers libellés sont choisis selon l’effectif des finishers avec un temps renseigné.

~~~text
count    mean  median
Country                               
United States   290178  13.269  13.252
United Kingdom   77810  12.966  12.922
Germany          53731  11.603  11.430
Australia        52679  12.075  11.886
France           36853  12.076  11.965
Canada           34029  12.882  12.796
Spain            23066  11.873  11.712
Brazil           21616  11.937  11.743
Sweden           19159  12.042  11.896
Italy            18695  12.045  11.882
~~~

Les dix libellés regroupent 627 816 participations. Les médianes vont de 11,430 h pour Germany à 13,252 h pour United States. Les effectifs, les divisions et les épreuves représentées diffèrent. Ces résultats ne permettent pas de classer le niveau sportif des nationalités.

#### D. Genre et classement général

~~~text
count     mean  median
Gender                         
Female  165054  1064.58  1026.0
Male    725317   835.56   745.0
~~~

Sur 890 371 participations avec un genre et un rang renseignés, la médiane est de 745 pour Male et de 1 026 pour Female. Les deux distributions se recouvrent. Une place faible est meilleure, mais les rangs bruts dépendent du nombre de participants et du périmètre du classement de chaque épreuve.

### 7.3. Analyse qualitative / qualitative

Ici, on repart de toutes les inscriptions, y compris les DNS. Chaque pourcentage a pour dénominateur l’effectif de la ligne, tous statuts confondus. La part de finishers parmi les inscrits ne mesure donc pas le taux de réussite des seuls partants. Les graphiques utilisent les proportions avant arrondi.

#### A. Genre et statut final

**Effectifs**

~~~text
Genre absent : 266
Inscriptions représentées : 1096453
finishStatus  Finisher    DNF    DNS    DQ  NC
Gender                                        
Female          165511  22632  18557   489  39
Male            726999  82846  76622  2679  79
~~~

**Pourcentages par ligne**

~~~text
finishStatus  Finisher      DNF     DNS      DQ      NC
Gender                                                 
Female         79.8690  10.9213  8.9549  0.2360  0.0188
Male           81.7565   9.3167  8.6167  0.3013  0.0089
~~~

Les 266 lignes sans genre sont hors de ce tableau. Sur les 1 096 453 inscriptions restantes, la part de finishers est de 79,87 % pour Female et de 81,76 % pour Male. La part de DNF est respectivement de 10,92 % et 9,32 %, celle de DNS de 8,95 % et 8,62 %. DQ représente environ 0,24 % et 0,30 %, et NC moins de 0,02 % dans chaque groupe. Les tableaux donnent les petites proportions difficiles à lire sur les barres.

#### B. Division et statut final

On reprend les 15 divisions les plus fréquentes parmi toutes les inscriptions. Les groupes peuvent différer de ceux retenus pour les temps.

**Effectifs**

~~~text
Inscriptions représentées : 1038375
finishStatus  Finisher    DNF    DNS   DQ  NC
Division                                     
M40-44          145916  14602  15335  559   7
M35-39          129917  13039  11518  411   6
M45-49          118489  12723  14522  454  10
M30-34          104151   9396   8052  313   7
M50-54           81078  10060  10465  344  12
M25-29           57630   4942   4158  188   5
M55-59           38296   6108   5332  184   9
F40-44           30893   3790   3318   81   6
F35-39           28378   3257   2854   84   3
F30-34           26725   2643   2261   57   1
F45-49           24869   3577   3113   72   9
F50-54           16854   2977   2366   68   7
M60-64           15548   3485   2558   83   8
M18-24           18102   1816   1291   51   4
F25-29           16117   1558   1210   39   4
~~~

**Pourcentages par ligne**

~~~text
finishStatus  Finisher      DNF      DNS      DQ      NC
Division                                                
M40-44         82.7099   8.2769   8.6924  0.3169  0.0040
M35-39         83.8764   8.4182   7.4362  0.2653  0.0039
M45-49         81.0469   8.7026   9.9331  0.3105  0.0068
M30-34         85.4264   7.7068   6.6044  0.2567  0.0057
M50-54         79.5202   9.8667  10.2639  0.3374  0.0118
M25-29         86.1139   7.3846   6.2131  0.2809  0.0075
M55-59         76.7009  12.2334  10.6792  0.3685  0.0180
F40-44         81.1095   9.9506   8.7114  0.2127  0.0158
F35-39         82.0743   9.4198   8.2543  0.2429  0.0087
F30-34         84.3406   8.3410   7.1354  0.1799  0.0032
F45-49         78.5999  11.3053   9.8388  0.2276  0.0284
F50-54         75.6735  13.3666  10.6232  0.3053  0.0314
M60-64         71.7093  16.0732  11.7978  0.3828  0.0369
M18-24         85.1298   8.5403   6.0713  0.2398  0.0188
F25-29         85.1490   8.2312   6.3926  0.2060  0.0211
~~~

Les 15 divisions couvrent 1 038 375 inscriptions. La part de finishers va de 71,71 % en M60-64 (21 682 inscriptions) à 86,11 % en M25-29 (66 923). Les DNF représentent respectivement 16,07 % et 7,38 %, et les DNS 11,80 % et 6,21 %. Les différences portent donc à la fois sur les abandons et les absences au départ. DQ et NC restent sous 0,4 % chacun dans les 15 divisions.

#### C. Pays et statut final

On reprend les effectifs des pays de l’audit pour choisir les dix libellés les plus représentés, hors Unknown et valeurs manquantes.

**Effectifs**

~~~text
Inscriptions représentées : 775273
finishStatus    Finisher    DNF    DNS   DQ  NC
Country                                        
United States     290713  41128  36998  519  59
United Kingdom     77965   8857   8258  281   5
Germany            53797   6840   5231  185   9
Australia          53119   3587   3768   40   3
France             36926   4131   2570  221   1
Canada             34104   3612   2998   59   4
Spain              23119   2269   2082  167   0
Brazil             21654   1846   2405  168   1
Sweden             19179   1414   2372   59   0
Italy              18714   1921   1749  166   0
~~~

**Pourcentages par ligne**

~~~text
finishStatus    Finisher      DNF      DNS      DQ      NC
Country                                                   
United States    78.6951  11.1332  10.0152  0.1405  0.0160
United Kingdom   81.7535   9.2874   8.6593  0.2947  0.0052
Germany          81.4341  10.3539   7.9183  0.2800  0.0136
Australia        87.7753   5.9273   6.2263  0.0661  0.0050
France           84.2117   9.4210   5.8610  0.5040  0.0023
Canada           83.6354   8.8579   7.3522  0.1447  0.0098
Spain            83.6524   8.2100   7.5334  0.6043  0.0000
Brazil           83.0482   7.0798   9.2237  0.6443  0.0038
Sweden           83.3000   6.1414  10.3023  0.2563  0.0000
Italy            82.9889   8.5188   7.7561  0.7361  0.0000
~~~

Ces dix libellés représentent 775 273 inscriptions. La part de finishers va de 78,70 % pour United States (369 417 inscriptions) à 87,78 % pour Australia (60 517). Les parts de DNF et de DNS sont respectivement de 11,13 % et 10,02 % pour United States, contre 5,93 % et 6,23 % pour Australia. Chaque part de DQ ou de NC reste sous 1 %. Les écarts peuvent refléter les épreuves représentées et les conventions de saisie des pays.

### 7.4. Synthèse des relations avec les variables cibles

**Régression — `overallTime`**  
Le temps total augmente généralement avec les temps de natation, de vélo et de course à pied. La relation est moins serrée en natation. Les temps médians varient aussi selon le genre, la division et le libellé de pays, avec des populations de tailles différentes.

**Classification — `finishStatus`**  
Finisher domine dans tous les groupes étudiés. La part de finishers varie d’environ 1,9 point entre les deux genres renseignés, de 14,4 points entre les divisions extrêmes retenues et de 9,1 points entre les libellés de pays extrêmes retenus. Ces écarts décrivent les inscriptions. DNS et DNF gardent des significations différentes.

**Classement — `overallRank`**  
Les temps totaux plus longs sont généralement associés à de moins bonnes places. Les médianes par genre diffèrent, mais le même temps peut donner des rangs très différents d’une course à l’autre.

**Disponibilité pour la prédiction**  
Si l’équipe confirme une prédiction avant le départ, on pourra examiner le genre, la division et le pays à condition qu’ils soient connus à cet instant. Les temps et rangs des disciplines, le temps total, le rang général et le statut final sont des résultats de course. Les employer comme entrées avant le départ créerait une fuite de données, même si leur corrélation avec la cible est forte.

### 7.5. Conclusion de l'analyse bivariée

| Première variable | Deuxième variable | Méthode | Résultat principal | Interprétation | Limite |
|---|---|---|---|---|---|
| swimTime | overallTime | Pearson et Spearman | 0,5771 et 0,6100 | Tendance positive dispersée | La natation fait partie du total |
| bikeTime | overallTime | Pearson et Spearman | 0,8865 et 0,8933 | Relation linéaire marquée | Le vélo fait partie du total |
| runTime | overallTime | Pearson et Spearman | 0,8337 et 0,8942 | Ordre des durées proche de celui des totaux | Points isolés et composante du total |
| overallTime | overallRank | Pearson et Spearman | 0,7454 et 0,7697 | Une durée plus longue va souvent avec un rang plus élevé | Taille et niveau de la course |
| Gender | overallTime | Médianes et boîtes | Écart proche de 59 min | Distributions décalées mais superposées | Composition des groupes |
| Division | overallTime | Médianes et boîtes | 11,918 à 13,978 h | Médianes variables | 15 divisions retenues |
| Country | overallTime | Médianes et barres | 11,430 à 13,252 h | Écart entre les groupes observés | Épreuves et libellés hétérogènes |
| Gender | overallRank | Médianes et boîtes | 745 et 1 026 | Rangs médians différents | Classements propres à chaque course |
| Gender | finishStatus | Tableau croisé | 79,87 à 81,76 % de finishers | Écart de 1,89 point | 266 genres manquants |
| Division | finishStatus | Tableau croisé | 71,71 à 86,11 % de finishers | Les parts de DNF et DNS varient | Effectifs différents |
| Country | finishStatus | Tableau croisé | 78,70 à 87,78 % de finishers | Répartitions variables | Dix libellés, hors Unknown |

Le vélo et la course à pied sont les deux disciplines les plus liées au temps total dans les paires étudiées. Pour les statuts, la présence des DNS change le sens du pourcentage de finishers. Ces résultats restent descriptifs. Ils ne démontrent aucune causalité et ne fixent aucune sélection de variables.

### Graphiques, difficultés et vérifications

- Quatre nuages de points, trois boîtes à moustaches (temps par genre et division, rang par genre), un diagramme horizontal des médianes par pays et trois graphiques empilés à 100 %. Les 11 graphiques sont intégrés au notebook.
- La superposition des points rendait les graphiques difficiles à lire sur le fichier complet. Pour chaque paire, 10 000 lignes ont été tirées avec la graine 42 uniquement pour l’affichage. Les coefficients portent sur les paires complètes. Les tableaux permettent de lire les petites proportions de DQ et NC.
- Fichiers modifiés — `notebooks/01_EDA.ipynb` et `SUIVI_MACHINE_LEARNING.md`. Les 145 premières cellules sont conservées. Le notebook comprend 190 cellules dont 116 de code.
- Exécution complète dans .venv depuis notebooks/ avec nbclient et validation nbformat. Les avertissements habituels ZeroMQ et TCP n’ont pas bloqué l’exécution. Les pourcentages non arrondis totalisent 100 % dans chaque groupe. Les dimensions de df (1 096 719 × 19), ses types, les noms de colonnes et les empreintes des lignes avec index ont été contrôlés avant et après cette partie. Empreinte SHA-256 du CSV identique à celle de la réorganisation.
- Aucun changement définitif des données, sélection de variables, découpage ou entraînement. La partie 7 a ensuite été officiellement validée.

## Partie 8 — Analyse multivariée

Le membre a validé la partie 7. Chaque ligne représente une participation. Les quatre temps en secondes et les cinq rangs concernent les finishers. Les identifiants ne figurent pas dans ces matrices.

### 8.1. Corrélations et effectifs

**Effectifs par paire**

|  | overallTime | swimTime | bikeTime | runTime | divisionRank | overallRank | swimRank | bikeRank | runRank |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| overallTime | 890154 | 868724 | 886036 | 887304 | 887884 | 890154 | 867913 | 885229 | 886501 |
| swimTime | 868724 | 869475 | 865629 | 865992 | 866839 | 869124 | 868664 | 864824 | 865197 |
| bikeTime | 886036 | 865629 | 886691 | 884752 | 884068 | 886372 | 864819 | 885878 | 883954 |
| runTime | 887304 | 865992 | 884752 | 887474 | 885064 | 887327 | 865182 | 883945 | 886659 |
| divisionRank | 887884 | 866839 | 884068 | 885064 | 888260 | 888260 | 866028 | 883262 | 884259 |
| overallRank | 890154 | 869124 | 886372 | 887327 | 888260 | 890567 | 868313 | 885566 | 886527 |
| swimRank | 867913 | 868664 | 864819 | 865182 | 866028 | 868313 | 868664 | 864824 | 865197 |
| bikeRank | 885229 | 864824 | 885878 | 883945 | 883262 | 885566 | 864824 | 885885 | 883959 |
| runRank | 886501 | 865197 | 883954 | 886659 | 884259 | 886527 | 865197 | 883959 | 886674 |

Les 892 707 finishers n’ont pas tous neuf résultats renseignés. Hors diagonale, on utilise entre 864 819 et 890 154 participations selon la paire. Par exemple, 865 629 lignes permettent de comparer les temps de natation et de vélo.

#### A. Matrice de Pearson

Pearson décrit les relations linéaires. Pour chaque paire, Pandas utilise toutes les lignes où les deux mesures sont disponibles. Les valeurs extrêmes restent dans les calculs.

**Pearson**

|  | overallTime | swimTime | bikeTime | runTime | divisionRank | overallRank | swimRank | bikeRank | runRank |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| overallTime | 1.0000 | 0.5771 | 0.8865 | 0.8337 | 0.3086 | 0.7454 | 0.5048 | 0.6823 | 0.6840 |
| swimTime | 0.5771 | 1.0000 | 0.4564 | 0.3744 | 0.2143 | 0.4614 | 0.6792 | 0.4371 | 0.3341 |
| bikeTime | 0.8865 | 0.4564 | 1.0000 | 0.6119 | 0.2208 | 0.6112 | 0.4140 | 0.6732 | 0.4618 |
| runTime | 0.8337 | 0.3744 | 0.6119 | 1.0000 | 0.2886 | 0.6605 | 0.3487 | 0.5222 | 0.7272 |
| divisionRank | 0.3086 | 0.2143 | 0.2208 | 0.2886 | 1.0000 | 0.4946 | 0.3623 | 0.4307 | 0.4819 |
| overallRank | 0.7454 | 0.4614 | 0.6112 | 0.6605 | 0.4946 | 1.0000 | 0.7304 | 0.9277 | 0.9304 |
| swimRank | 0.5048 | 0.6792 | 0.4140 | 0.3487 | 0.3623 | 0.7304 | 1.0000 | 0.7000 | 0.5784 |
| bikeRank | 0.6823 | 0.4371 | 0.6732 | 0.5222 | 0.4307 | 0.9277 | 0.7000 | 1.0000 | 0.7594 |
| runRank | 0.6840 | 0.3341 | 0.4618 | 0.7272 | 0.4819 | 0.9304 | 0.5784 | 0.7594 | 1.0000 |

Hors diagonale, les relations linéaires les plus fortes associent le rang général au rang à pied (0,9304) et au rang à vélo (0,9277). Les plus faibles associent le rang dans la division aux temps de natation (0,2143) et de vélo (0,2208). On compare ici des divisions de tailles différentes.

#### B. Matrice de Spearman

Spearman compare l’ordre des observations. Il permet de repérer une tendance croissante ou décroissante même si elle ne suit pas une droite. Il convient particulièrement aux rangs, car un écart de dix places ne représente pas un écart de temps fixe.

**Spearman**

|  | overallTime | swimTime | bikeTime | runTime | divisionRank | overallRank | swimRank | bikeRank | runRank |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| overallTime | 1.0000 | 0.6100 | 0.8933 | 0.8942 | 0.4162 | 0.7697 | 0.5193 | 0.7046 | 0.7081 |
| swimTime | 0.6100 | 1.0000 | 0.5098 | 0.4419 | 0.2968 | 0.5186 | 0.7626 | 0.4891 | 0.3812 |
| bikeTime | 0.8933 | 0.5098 | 1.0000 | 0.6630 | 0.3093 | 0.6428 | 0.4392 | 0.7040 | 0.4971 |
| runTime | 0.8942 | 0.4419 | 0.6630 | 1.0000 | 0.4241 | 0.7346 | 0.3961 | 0.5729 | 0.7989 |
| divisionRank | 0.4162 | 0.2968 | 0.3093 | 0.4241 | 1.0000 | 0.6044 | 0.4492 | 0.5229 | 0.5936 |
| overallRank | 0.7697 | 0.5186 | 0.6428 | 0.7346 | 0.6044 | 1.0000 | 0.7260 | 0.9268 | 0.9302 |
| swimRank | 0.5193 | 0.7626 | 0.4392 | 0.3961 | 0.4492 | 0.7260 | 1.0000 | 0.6936 | 0.5794 |
| bikeRank | 0.7046 | 0.4891 | 0.7040 | 0.5729 | 0.5229 | 0.9268 | 0.6936 | 1.0000 | 0.7630 |
| runRank | 0.7081 | 0.3812 | 0.4971 | 0.7989 | 0.5936 | 0.9302 | 0.5794 | 0.7630 | 1.0000 |

Spearman confirme les deux relations les plus fortes et la plus faible (natation et rang de division, 0,2968). Il donne parfois un coefficient plus élevé. Par exemple, pour le temps à pied et le rang de division, on passe de 0,2886 à 0,4241. Les deux méthodes ne résument donc pas toujours la relation de la même façon.

### 8.2. Relations entre les disciplines

| Paire | Effectif | Pearson | Spearman |
|---|---:|---:|---:|
| Temps natation et vélo | 865 629 | 0,4564 | 0,5098 |
| Temps natation et course à pied | 865 992 | 0,3744 | 0,4419 |
| Temps vélo et course à pied | 884 752 | 0,6119 | 0,6630 |
| Temps et rang en natation | 868 664 | 0,6792 | 0,7626 |
| Temps et rang à vélo | 885 878 | 0,6732 | 0,7040 |
| Temps et rang à pied | 886 659 | 0,7272 | 0,7989 |
| Rang en natation et rang général | 868 313 | 0,7304 | 0,7260 |
| Rang à vélo et rang général | 885 566 | 0,9277 | 0,9268 |
| Rang à pied et rang général | 886 527 | 0,9304 | 0,9302 |

Les temps courts dans une discipline vont souvent avec des temps courts dans les autres. Cette tendance est plus nette entre le vélo et la course à pied. Elle ne garantit pas qu’un bon nageur sera aussi un bon coureur.

Une durée plus courte est généralement associée à un rang plus petit, donc à une meilleure place. Les rangs de vélo et de course à pied sont aussi les plus liés entre eux (Spearman de 0,7630, contre 0,6936 pour natation et vélo et 0,5794 pour natation et course à pied). La taille et le niveau des pelotons varient selon les compétitions.

### 8.3. Visualisation multivariée avec Pairplot

Pour observer les mêmes participations dans chaque panneau, on retient ici les finishers dont les quatre temps sont disponibles. Les matrices précédentes conservent leurs effectifs par paire.

**Participations éligibles au pairplot**

~~~text
863719
~~~

Le graphique montre 3 000 participations tirées au hasard parmi les 863 719 finishers dont les quatre temps sont renseignés. Sur la diagonale, chaque histogramme représente une durée. Sous la diagonale, chaque point compare deux temps de la même participation.

Les nuages du vélo et de la course à pied avec le temps total forment des bandes ascendantes. La natation est plus dispersée. Quelques points s’écartent du groupe principal, notamment des temps à pied supérieurs à 10 heures. Le graphique seul ne permet pas de les déclarer erronés.

### 8.4. Genre, division et temps total

On vérifie d’abord la cohérence des deux champs sur toutes les inscriptions des douze divisions. On limitera ensuite la comparaison des temps aux finishers ayant un temps total renseigné.

**Cohérence entre division et genre**

~~~text
Gender    Female    Male
Division                
F25-29     18926       2
F30-34     31685       2
F35-39     34570       6
F40-44     38081       7
F45-49     31605      35
F50-54     22267       5
M25-29       158   66765
M30-34       316  121603
M35-39       342  154549
M40-44       391  176028
M45-49       346  145852
M50-54       323  101636
~~~

**Vérification des inscriptions**

~~~text
Inscriptions : 945500
Désaccords : 1933
Genre absent : 0
~~~

Sur 945 500 inscriptions, aucun genre ne manque. Le préfixe de la division diffère de l’initiale du genre pour 1 933 lignes (0,20 %), dont 1 876 avec un préfixe M et le genre Female, et 57 dans le sens inverse. On ne sait pas quel champ est en cause.

On présente d’abord les résultats par division d’origine. Pour le graphique et les tableaux par âge, on lit uniquement la tranche dans `Division` et on conserve `Gender` tel quel. Les deux regroupements ont donc des effectifs légèrement différents.

**Finishers avec temps renseigné**

~~~text
Temps étudiés : 778858
Désaccords parmi ces temps : 1712
~~~

**Temps en heures par division d’origine**

~~~text
           count    mean  median
Division                        
F25-29     16069  13.050  12.924
F30-34     26623  13.096  12.981
F35-39     28261  13.257  13.201
F40-44     30803  13.451  13.416
F45-49     24800  13.656  13.647
F50-54     16809  13.956  13.978
M25-29     57478  12.207  11.997
M30-34    103851  12.139  11.918
M35-39    129548  12.238  12.028
M40-44    145546  12.431  12.271
M45-49    118189  12.655  12.530
M50-54     80881  12.979  12.885
~~~

**Temps en heures par tranche et genre renseigné**

~~~text
                 count    mean  median
Tranche Gender                        
25-29   Female   16203  13.043  12.918
        Male     57344  12.208  11.997
30-34   Female   26910  13.082  12.968
        Male    103564  12.140  11.919
35-39   Female   28567  13.244  13.187
        Male    129242  12.239  12.029
40-44   Female   31148  13.438  13.404
        Male    145201  12.432  12.271
45-49   Female   25071  13.640  13.632
        Male    117918  12.656  12.531
50-54   Female   17082  13.940  13.965
        Male     80608  12.979  12.885
~~~

Parmi les 778 858 temps renseignés, 1 712 correspondent à un désaccord entre les deux champs. Dans les six tranches, la médiane du groupe Female dépasse celle du groupe Male d’environ 55 à 69 minutes. Le plus grand écart apparaît chez les 35–39 ans.

La médiane la plus basse se situe chez les 25–29 ans pour Female (12,918 h) et les 30–34 ans pour Male (11,919 h). À partir de 30–34 ans, les médianes augmentent dans les deux groupes. Ces comparaisons portent sur des inscriptions à des courses différentes. Elles ne permettent pas d’isoler un effet causal du genre ou de l’âge.

### 8.5. Genre, division et statut final

On revient à toutes les inscriptions des douze divisions, DNS compris. Chaque groupe associe une tranche d’âge et le genre renseigné. Une ligne du tableau totalise 100 % avant arrondi. La part de finishers parmi les inscrits ne mesure pas le taux de réussite des seuls partants.

**Statuts et effectifs**

~~~text
finishStatus    Finisher    DNF    DNS   DQ  NC  Effectif
Tranche Gender                                           
25-29   Female     16252   1573   1215   40   4     19084
        Male       57495   4927   4153  187   5     66767
30-34   Female     27013   2656   2273   58   1     32001
        Male      103863   9383   8040  312   7    121605
35-39   Female     28684   3278   2862   85   3     34912
        Male      129611  13018  11510  410   6    154555
40-44   Female     31239   3815   3331   81   6     38472
        Male      145570  14577  15322  559   7    176035
45-49   Female     25140   3601   3129   72   9     31951
        Male      118218  12699  14506  454  10    145887
50-54   Female     17127   3005   2382   69   7     22590
        Male       80805  10032  10449  343  12    101641
~~~

**Pourcentages par groupe, DNS compris**

~~~text
finishStatus    Finisher      DNF      DNS      DQ      NC
Tranche Gender                                            
25-29   Female   85.1603   8.2425   6.3666  0.2096  0.0210
        Male     86.1129   7.3794   6.2201  0.2801  0.0075
30-34   Female   84.4130   8.2997   7.1029  0.1812  0.0031
        Male     85.4101   7.7160   6.6116  0.2566  0.0058
35-39   Female   82.1609   9.3893   8.1978  0.2435  0.0086
        Male     83.8608   8.4229   7.4472  0.2653  0.0039
40-44   Female   81.1993   9.9163   8.6582  0.2105  0.0156
        Male     82.6938   8.2807   8.7040  0.3176  0.0040
45-49   Female   78.6830  11.2704   9.7931  0.2253  0.0282
        Male     81.0340   8.7047   9.9433  0.3112  0.0069
50-54   Female   75.8167  13.3023  10.5445  0.3054  0.0310
        Male     79.5004   9.8700  10.2803  0.3375  0.0118
~~~

Dans les six tranches étudiées, la part de finishers diminue d’une tranche à la suivante. De 25–29 à 50–54 ans, elle passe de 85,16 % à 75,82 % pour Female et de 86,11 % à 79,50 % pour Male. La part de DNF passe respectivement de 8,24 % à 13,30 % et de 7,38 % à 9,87 %. Chez Male, elle baisse légèrement entre 35–39 ans (8,42 %) et 40–44 ans (8,28 %).

Les effectifs changent la lecture des résultats. Parmi les 50–54 ans, on compte 3 005 DNF sur 22 590 inscriptions Female et 10 032 sur 101 641 inscriptions Male. Le groupe qui compte le plus de DNF a donc ici la proportion la plus faible. Les DNS font partie du dénominateur. Ces écarts entre groupes ne démontrent pas un effet causal de l’âge ou du genre.

### 8.6. Analyse de la multicolinéarité

Des entrées très liées peuvent rendre les coefficients d’une régression linéaire instables et difficiles à interpréter. On cherche les paires dont la corrélation absolue atteint 0,80 avec au moins une méthode. Ce seuil est indicatif. On ne garde que le triangle supérieur pour éviter la diagonale et les paires inversées.

**Paires atteignant 0,80 en valeur absolue**

~~~text
                      Pearson  Spearman
overallTime bikeTime   0.8865    0.8933
            runTime    0.8337    0.8942
overallRank bikeRank   0.9277    0.9268
            runRank    0.9304    0.9302
~~~

Quatre paires dépassent le seuil dans les deux matrices. La valeur de Spearman pour `runTime` et `runRank` apparaît à 0,80 sur la carte, mais vaut 0,7989 à quatre décimales. Le filtre utilise les coefficients avant arrondi.

- **Temps total et disciplines.** Le vélo et la course à pied entrent directement dans le temps total. Le lien est en partie mécanique.
- **Classement général et rangs des disciplines.** Les deux rangs très associés au classement général décrivent des résultats de la même compétition. Une relation avec la cible ne suffit pas à établir une multicolinéarité entre les entrées.
- **Entrées potentielles.** Les neuf colonnes étudiées sont des résultats indisponibles avant le départ. Si cette hypothèse de prédiction est confirmée, aucune ne pourra servir d’entrée. La matrice ne teste pas la redondance entre les futures entrées comme le genre et la division, dont le préfixe reprend souvent le genre.

Ce repérage par paires ne détecte pas toutes les dépendances entre plusieurs variables. Aucune variable n’est supprimée.

### 8.7. Synthèse de l'analyse multivariée

**Régression — `overallTime`**  
Le vélo et la course à pied sont les disciplines dont les durées évoluent le plus ensemble. Leurs corrélations de Spearman avec le temps total sont très proches (0,8933 et 0,8942), devant la natation (0,6100). Les médianes diffèrent selon le genre et la tranche d’âge. On peut étudier ces différences sans utiliser les temps de la course pour une prédiction avant le départ.

**Classification — `finishStatus`**  
Finisher domine dans chacun des douze groupes. Les parts de DNF et de DNS sont plus élevées chez les 50–54 ans que chez les 25–29 ans. DQ et NC représentent chacun moins de 0,4 % par groupe. Une bonne performance globale pourrait masquer de mauvais résultats sur ces statuts rares. Les cinq statuts restent distincts.

**Classement — `overallRank`**  
Le temps total et le rang général évoluent dans le même sens (Spearman de 0,7697). Les rangs à vélo et à pied sont liés entre eux et au classement général. Une même durée peut donner des places différentes selon le nombre et le niveau des participants.

| Variables étudiées | Méthode | Résultat principal | Interprétation | Limite |
|---|---|---|---|---|
| Durées des trois disciplines | Spearman et pairplot | Vélo–course à pied à 0,6630 | Les temps évoluent souvent ensemble | Le graphique montre un échantillon |
| Disciplines et temps total | Pearson et Spearman | Pearson de 0,8865 pour le vélo et 0,8337 à pied | Deux composantes importantes du total | Informations inconnues au départ |
| Temps, genre et tranche d’âge | Médianes groupées | Écart de 55 à 69 min environ | Les écarts varient selon la tranche | Désaccords entre genre et division |
| Statut, genre et tranche d’âge | Tableaux croisés et cartes | De 75,82 à 86,11 % de finishers | Répartition différente selon le groupe | DNS inclus et groupes de tailles inégales |
| Rangs des disciplines et rang général | Spearman | 0,9268 à vélo et 0,9302 à pied | Les bonnes places vont souvent ensemble | Taille des compétitions variable |

Les relations les plus fortes concernent des résultats obtenus au cours d’une même épreuve. Les comparaisons par âge et par genre apportent un autre éclairage, mais elles ne prouvent pas de causalité. Ces résultats restent descriptifs.

### Graphiques, difficultés et vérifications

- Six graphiques intégrés dans le notebook. Les deux cartes de corrélation utilisent la même échelle de −1 à +1. Le pairplot utilise 3 000 participations complètes avec random_state=42 pour limiter la superposition des points. Le diagramme en barres compare les temps médians. Deux cartes montrent les parts de Finisher et de DNF parmi les inscrits.
- Les principales limites sont les effectifs variables d’une paire à l’autre, les différences entre les compétitions et les désaccords entre le genre et le code de division. Aucun libellé corrigé. Le premier contrôle du nombre de paires a détecté des cases masquées conservées par stack() sous Pandas 3. La suppression des seules cases vides du tableau triangulaire a permis de vérifier les 36 paires distinctes sans toucher aux observations. Les tranches sont temporaires.
- Fichiers modifiés — `notebooks/01_EDA.ipynb` et `SUIVI_MACHINE_LEARNING.md`. Les 190 premières cellules sont conservées. Le notebook comprend 221 cellules dont 136 de code.
- Exécution complète dans .venv depuis notebooks/ avec nbclient et validation nbformat. Les avertissements habituels de ZeroMQ et TCP n’ont pas bloqué l’exécution. Les proportions totalisent 100 % avant arrondi dans chaque groupe. Contrôle des 36 paires hors diagonale et du nombre total d’inscriptions. Dimensions de df (1 096 719 × 19), types, noms des colonnes et empreintes des lignes avec index identiques avant et après l’analyse. Empreinte SHA-256 du CSV identique à celle de la réorganisation.
- Aucune transformation définitive, sélection de variable, séparation ou modélisation. La partie 8 est validée après les corrections rédactionnelles décrites ci-dessous.

## Partie 9 — Synthèse générale de l’EDA commune

**État au 20 décembre 2026** — Partie 8 validée après corrections. Partie 9 validée avant le nettoyage structurel.

### Corrections et résultats

- Les cellules 205 et 218 et les sections 8.3 et 8.5 de ce suivi contenaient une copie du commentaire de Pearson avec des caractères parasites. Elles décrivent maintenant le pairplot et les proportions de Finisher et de DNF par genre et tranche d’âge. Le bilan qualité de la cellule 107 et du suivi inclut les 1 933 désaccords sur 945 500 inscriptions. Aucune correction automatique des données.
- Les cellules 222 à 229 regroupent les résultats, les limites et les décisions à préparer. La synthèse s’appuie sur les 1 096 719 inscriptions de 587 courses, avec 529 970 identifiants d’athlètes distincts renseignés.
- Temps total médian de 12 h 32 min 30 s et rang médian de 801. Les 205 807 temps absents et 198 946 rangs absents doivent être interprétés selon le statut. Les 12 répétitions exactes restent à vérifier. Les 83 temps totaux atypiques selon l’IQR comprennent les 58 détectés par Z-score.
- Le vélo et la course à pied sont liés au temps total (Pearson de 0,8865 et 0,8337). Leurs rangs sont liés au classement général (Spearman de 0,9268 et 0,9302). Ces résultats sont indisponibles avant le départ. La part de finishers est de 81,398 % de toutes les inscriptions, DNS compris.
- À confirmer avec l’équipe — moment de prédiction, population de classification, traitement de DNS, DQ et NC, règles d’harmonisation et examen des incohérences. Country, Gender et Division pourraient être insuffisants pour une prédiction individuelle précise.
- La séparation commune reste prévue en partie 11 avec train_test_split (80/20, random_state=42). Un athlète ou une course peut figurer dans les deux ensembles. Les trois objectifs seront séparés en partie 12. Les paramètres statistiques seront appris sur le Train uniquement aux parties 13 à 15, sans imputation des cibles ni rééquilibrage du Test.

### Vérifications

- Fichiers modifiés — `notebooks/01_EDA.ipynb`, `SUIVI_MACHINE_LEARNING.md` et `README.md` pour synchroniser l’avancement.
- Notebook validé avec nbformat. 229 cellules, dont 136 de code et 93 Markdown. Les 136 cellules Python, leurs sorties et leurs graphiques sont identiques à la version précédente. Compilation de toutes les cellules Python et exécution des imports et du chargement dans .venv (1 096 719 × 19). Les analyses déjà exécutées en partie 8 n’ont pas été relancées.
- Empreinte SHA-256 du CSV conforme à celle de la réorganisation. Aucun nettoyage, Train/Test, entraînement ou export. La feuille de route en vigueur compte désormais 18 parties.

## Partie 10 — Nettoyage structurel commun

**20 décembre 2026.** La partie 10 a été officiellement validée avant la séparation commune.

### Transformations sur la copie

Les 12 copies exactes sont toutes des DNS. On conserve la première occurrence de chaque ligne. Il reste 1 096 707 lignes et aucun doublon exact.

Les 99 736 temps de natation courts ont reçu le préfixe `0:`. Par exemple, `48:19` donne 2 899 secondes et `1:05:41` donne 3 941 secondes. Les quatre colonnes de `df_clean` sont maintenant en secondes (`float64`). On conserve les absences sous forme de NaN. Aucun texte renseigné n’a échoué à la conversion et aucune durée n’est nulle ou négative.

Absences après retrait des copies, avant et après conversion, puis échecs, zéros et durées négatives.

~~~text
             Absences avant  Absences après  Échecs  Zéros  Négatives
overallTime          205795          205795       0      0          0
swimTime             149137          149137       0      0          0
bikeTime             160910          160910       0      0          0
runTime              206996          206996       0      0          0
~~~

Aucun espace en début ou en fin de libellé n’a été détecté. Les 35 correspondances de pays concernent 1 122 lignes. On passe de 681 à 646 libellés, ce qui ne donne pas un nombre de pays distincts. Les 10 occurrences de `Relay` ont rejoint `RELAY`. Le genre et les cinq statuts restent inchangés sur les lignes conservées.

Les correspondances affichées dans le notebook avant leur application ne changent que la casse et utilisent des graphies présentes dans le fichier. Les variantes de langue, les codes ambigus et Unknown sont conservés. Aucune catégorie rare n’a été regroupée sur la base de son effectif.

### Anomalies conservées

| Contrôle | Avant | Après | Pourquoi conserver ces lignes ? |
|---|---:|---:|---|
| Désaccord entre Gender et Division | 1 933 sur 945 500 | 1 933 sur 945 488 | Sur ces 12 divisions, on ne sait pas quel champ est fiable. |
| Total inférieur à la somme des disciplines | 1 809 sur 864 283 | 1 809 sur 864 283 | Les règles de chronométrage restent à vérifier. |
| Finishers sans temps total | 2 553 | 2 553 | Ils peuvent servir à la classification. Leur temps ne sera pas imputé. |
| Finishers sans rang général | 2 140 | 2 140 | Leur statut reste connu. Leur rang ne sera pas imputé. |
| DNS avec temps total | 267 | 267 | Il faut confronter le statut au résultat avant de décider de leur éligibilité. |
| Répétitions course et dossard | 52 | 40 | Les autres champs peuvent différer. |
| Répétitions course et athlète identifié | 1 200 | 1 188 | Une clé répétée ne prouve pas que les lignes sont identiques. |

Les deux derniers contrôles comptent les répétitions après la première occurrence. Les effectifs peuvent se recouper. On examinera la pertinence de chaque ligne pour le temps, le statut et le classement dans les préparations spécifiques.

### Valeurs manquantes restantes

~~~text
bib                  0
Name               206
athleteLink      76217
Country              2
Gender             266
Division            40
divLink          27380
divisionRank    201011
overallTime     205795
overallRank     198934
swimTime        149137
swimRank        149999
bikeTime        160910
bikeRank        161733
runTime         206996
runRank         207795
finishStatus         0
raceID               0
athleteID        76217
dtype: int64
~~~

### Statuts après nettoyage

~~~text
finishStatus
Finisher    892707
DNF         105522
DNS          95191
DQ            3169
NC             118
Name: count, dtype: int64
~~~

### Décisions en attente

L’équipe doit confirmer le moment de la prédiction, la définition des classes et le traitement de DNS, DQ et NC. Les incohérences non résolues restent documentées. Aucune cible ne sera imputée. Aucun temps atypique supprimé ou plafonné. Les seuils statistiques et les paramètres d’imputation des entrées seront appris sur le Train uniquement dans les parties 13 à 15.

### Exécution et vérifications

- Fichiers modifiés — `notebooks/01_EDA.ipynb`, `SUIVI_MACHINE_LEARNING.md` et `README.md` pour l’avancement. Les 229 cellules initiales sont inchangées. Ajout de 45 cellules dont 38 de code. Total de 274 cellules dont 174 Python et 100 Markdown.
- Exécution ciblée avec nbclient depuis notebooks/ sous .venv. Imports, chargement du CSV puis toutes les nouvelles cellules, sans refaire l’EDA. Validation nbformat et compilation de toutes les cellules Python. Avertissements Jupyter habituels sous Windows, sans erreur bloquante.
- Les dimensions de df (1 096 719 × 19), les types et les empreintes de chaque ligne avec son index sont inchangés. Empreinte SHA-256 du CSV identique à celle de la réorganisation. Les 19 colonnes de df_clean sont dans l’ordre initial. Les index concordent exactement avec les premières occurrences de df. Les champs non transformés ont été comparés aux valeurs d’origine et les masques de valeurs manquantes sont inchangés après dédoublonnage.
- Aucun export, découpage Train/Test ou modèle. Pour retrouver df_clean dans un nouveau noyau, exécuter les cellules 2 et 10 puis la partie 10. Les données nettoyées restent en mémoire pendant la session.

## Partie 11 — Séparation Train/Test commune

La partie 10 est officiellement validée. La partie 11 est officiellement validée. Le tirage commun utilise `train_test_split(df_clean, test_size=0.2, random_state=42)`, sans stratification ni regroupement. Il est reproductible à données et ordre des lignes identiques. Les index d’origine et les trois cibles sont conservés.

### Répartition de finishStatus

| Statut | Train | Train (%) | Test | Test (%) |
|---|---:|---:|---:|---:|
| Finisher | 713 894 | 81,367960 | 178 813 | 81,522463 |
| DNF | 84 568 | 9,638862 | 20 954 | 9,553118 |
| DNS | 76 273 | 8,693417 | 18 918 | 8,624887 |
| DQ | 2 529 | 0,288249 | 640 | 0,291782 |
| NC | 101 | 0,011512 | 17 | 0,007750 |

Les cinq statuts apparaissent dans les deux ensembles. La part de finishers passe de 81,368 % dans le Train à 81,522 % dans le Test. C’est le plus grand écart observé, environ 0,15 point de pourcentage. Les proportions sont proches malgré l’absence de stratification. Le statut NC reste très rare, avec seulement 17 inscriptions dans le Test.

### 11.6. Bilan de la séparation

| Ensemble | Lignes | Colonnes | Part des lignes |
|---|---:|---:|---:|
| Train | 877 365 | 19 | 79,99995 % |
| Test | 219 342 | 19 | 20,00005 % |

Le léger écart avec 80/20 vient de l’arrondi à un nombre entier de lignes. Les deux ensembles couvrent exactement les 1 096 707 index de `df_clean`, sans index commun. Ils conservent les mêmes colonnes dans le même ordre et les proportions des cinq statuts restent proches.

Le tirage se fait par inscription. **90 846 identifiants d’athlètes renseignés et les 587 compétitions** apparaissent dans les deux ensembles. Le Test permet donc d’évaluer des inscriptions mises de côté, sans garantir que les athlètes ou les courses soient entièrement nouveaux.

On gardera cette répartition pour le temps total, le statut final et le classement. Les paramètres d’imputation des entrées, d’encodage et de normalisation seront appris sur le Train uniquement, puis appliqués au Test.

### Exécution et contrôles

- Fichiers modifiés — `notebooks/01_EDA.ipynb`, `SUIVI_MACHINE_LEARNING.md` et `README.md`. Les 274 cellules précédentes sont inchangées. Ajout de 21 cellules (15 Python et 6 Markdown). Total de 295 cellules, dont 189 Python et 106 Markdown.
- Dans .venv, exécution ciblée des imports et du chargement, des instructions de reconstruction de df_clean, puis de toutes les cellules de la partie 11. Les avertissements habituels de ZeroMQ et TCP sous Windows n’ont pas bloqué l’exécution. Structure validée avec nbformat et syntaxe de toutes les cellules Python vérifiée.
- Les empreintes des lignes, index compris, et les types de df (1 096 719 × 19) et df_clean (1 096 707 × 19) sont restés identiques avant et après le tirage. Les empreintes des lignes du Train et du Test correspondent à celles de df_clean aux mêmes index. Les index sont uniques dans chaque ensemble. Empreinte SHA-256 du CSV conforme à celle de la réorganisation.
- Aucun export. Pour recréer les ensembles en mémoire, exécuter les cellules 2 et 10, puis les parties 10 et 11. Aucun recodage, rééquilibrage, découpage par objectif, entraînement ni séparation X/y.

## Partie 12 — Séparation des trois problématiques

| Problématique | Cible | Lignes Train | Lignes Test | Colonnes par ensemble | Critères de sélection |
|---|---|---:|---:|---:|---|
| Régression | `overallTime` | 711 846 | 178 308 | 19 | Finisher avec temps en secondes renseigné et strictement positif |
| Classification | `finishStatus` | 798 462 | 199 767 | 19 | Finisher ou DNF |
| Classement | `overallRank` | 712 182 | 178 385 | 19 | Finisher avec rang renseigné et strictement positif |

Les filtres conservent les index et toutes les colonnes. Une inscription peut satisfaire plusieurs critères. Un finisher sans temps valide peut par exemple avoir un rang valide. Les données communes conservent les cinq statuts. La classification provisoire compte 713 894 finishers et 84 568 DNF dans le Train, puis 178 813 finishers et 20 954 DNF dans le Test.

### Fichiers et reprise

Les modifications concernent [01_EDA.ipynb](notebooks/01_EDA.ipynb), [README.md](README.md) et [SUIVI_MACHINE_LEARNING.md](SUIVI_MACHINE_LEARNING.md). Les trois notebooks spécifiques chargent désormais leurs propres fichiers intermédiaires.

| Notebook créé | Train | Test | Évaluation finale |
|---|---|---|---|
| [Régression](notebooks/02_Preprocessing_Regression.ipynb) | `df_reg_train` | `df_reg_test` | Test commun |
| [Classification](notebooks/03_Preprocessing_Classification.ipynb) | `df_class_train` | `df_class_test` | Test commun |
| [Classement](notebooks/04_Preprocessing_Ranking.ipynb) | `df_rank_train` | `df_rank_test` | Test commun |

Les six fichiers locaux `train.csv` et `test.csv` des dossiers `data/intermediate/regression/`, `classification/` et `ranking/` contiennent les 19 colonnes et l’index d’origine. Ils incluent des données personnelles et sont exclus de Git. Les fichiers finaux de `data/processed/` sont décrits en partie 17.

Si les fichiers intermédiaires sont déjà présents, ouvrir directement le notebook voulu depuis `notebooks/` dans un noyau neuf. Sinon, dans `01_EDA.ipynb`, lancer les cellules 2 et 10 puis les parties 10 à 12, section 12.5 comprise. Si les six DataFrames sont déjà en mémoire, seule la section 12.5 est nécessaire. Elle remplace les CSV intermédiaires existants.

### Décisions et prévention des fuites

L’équipe doit confirmer la prédiction avant le départ, les classes retenues (notamment le sort de DNS, DQ et NC) et le rang brut, dont l’interprétation dépend du nombre de classés. Les variables explicatives devront être connues au moment choisi. Aucun résultat futur de la course ne servira d’entrée.

Les paramètres du preprocessing sont ajustés sur le Train. Réserver le Test à l’évaluation finale. La décision de partie 17 remplace le projet initial de validation croisée.

### Vérifications de la partie 12

Les six tableaux correspondent exactement aux lignes attendues de leur ensemble commun, sans index partagé entre Train et Test. Les cibles sont valides. Les quatre DataFrames communs, les 295 cellules précédentes avec leurs sorties et le CSV original sont inchangés. Les quatre notebooks sont valides.

Le notebook commun passe à 322 cellules avec 19 cellules Python exécutées et 8 cellules Markdown ajoutées (296 à 322). Chaque nouveau notebook contient cinq cellules Markdown. La régression exclut 165 519 lignes du Train et 41 034 du Test. Les DNF représentent 10,59 % et 10,49 % des ensembles de classification. Le rang médian du Train est de 795.

Exécution ciblée dans un noyau neuf de `.venv` avec les cellules de reconstruction des parties 10 et 11. Aucun tirage supplémentaire en partie 12. Les avertissements ZeroMQ et TCP du noyau Windows ont été non bloquants. Contrôles hors notebook par empreintes des lignes et des index, comparaison des types, des colonnes et des sous-ensembles, vérification SHA-256 du CSV, validation nbformat et compilation des cellules Python. Aucune séparation X/y, transformation apprise, validation croisée ou modélisation effectuée.

## Partie 13 — Préparation de la régression

Le [notebook de régression](notebooks/02_Preprocessing_Regression.ipynb) prépare les données pour prédire `overallTime` en secondes chez les finishers. L’hypothèse d’une prédiction avant le départ reste à confirmer. Les temps intermédiaires, rangs, statuts et identifiants sont exclus des entrées. Aucune nouvelle séparation.

| Étape | Résultat | Justification |
|---|---|---|
| Sélection | `Country`, `Gender`, `Division` | Informations supposées connues avant le départ |
| Pays | 2 absences dans le Train, 0 dans le Test. Mode du Train, `United States` | Garder les lignes avec une règle simple |
| Genre et division | 156 et 21 absences dans le Train, 40 et 9 dans le Test. Catégorie `Non renseigné` | Éviter d’attribuer un genre ou une tranche d’âge |
| Temps atypiques | 62 selon l’IQR, 42 selon le Z-score. Aucun retrait | Une valeur extrême ne prouve pas une erreur |
| Tranches d’âge | Extraction exploratoire sur le Train uniquement | Les trois mesures dépendent de la division et manquent pour 15 045 lignes |
| Encodage | Matrices creuses de 711 846 × 603 et 178 308 × 603 | Même ordre de colonnes, sans hiérarchie artificielle |
| Échelle | Aucun changement | Indicateurs binaires et cible en secondes |

La moitié des temps se situe entre 40 528 et 50 291 secondes, avec une médiane de 45 152 secondes. Les extrêmes vont de 22 138 à 84 600 secondes.

L’IQR signale **62 temps** hors de l’intervalle [25 883,5 à 64 935,5] secondes. Le Z-score en signale **42** hors de l’intervalle plus large [25 461,77 à 65 619,09] secondes. Ces 42 temps font aussi partie des 62 premiers. On ne les additionne pas. Un temps exceptionnel peut être réel. On conserve toutes les observations du Train et du Test.

On peut lire les bornes de **696 801** tranches du Train. Pour les 15 045 autres inscriptions, les trois valeurs restent manquantes. Par exemple, `M40-44` donne 40, 44 et 42 ans. Le milieu se déduit des deux bornes et les trois nombres reprennent une information déjà présente dans la division. On garde donc `Division` seule pour cette première version.

Après remplacement, on obtient 528 modalités de pays, 3 de genre et 72 de division, soit **603 colonnes**. Des valeurs de `Country` comme `---` ou `1` méritent un contrôle. On les conserve sans leur attribuer de pays.

Pour 54 lignes du Test, au moins une catégorie est inconnue. L’encodeur laisse à zéro les indicateurs de la variable concernée. Les autres variables restent encodées normalement.

### Fichiers et contrôles

- `notebooks/01_EDA.ipynb` conserve les 322 cellules initiales et leurs résultats. La section 12.5 ajoute 12 cellules. Les six CSV de `data/intermediate/` respectent les dimensions de la partie 12, avec l’index enregistré séparément. Comparaison complète, valeurs et index compris, par blocs de 20 000 lignes. Le premier essai de relecture intégrale dans le noyau EDA a dépassé la mémoire disponible. Le contrôle du notebook lit désormais l’index et les en-têtes.
- `notebooks/02_Preprocessing_Regression.ipynb` exécuté intégralement dans un noyau neuf de `.venv`, avec histogramme et boîte à moustaches. Les entrées brutes ont 3 colonnes pour 711 846 et 178 308 lignes. Les deux séries cibles ont respectivement 711 846 et 178 308 valeurs positives et complètes. Les index sont uniques, alignés et disjoints entre Train et Test. Aucun manque dans les entrées complétées ni dans les matrices encodées. Les X et y bruts correspondent aux colonnes des fichiers sources.
- `notebooks/03_Preprocessing_Classification.ipynb` et `notebooks/04_Preprocessing_Ranking.ipynb` chargent chacun leurs fichiers dans un noyau indépendant. Seuls le chargement et les dimensions ont été exécutés. Aucun preprocessing des parties 14 ou 15.
- `.gitignore` exclut le dossier intermédiaire. `README.md` et `SUIVI_MACHINE_LEARNING.md` décrivent la reprise autonome. Les quatre notebooks sont validés avec nbformat. L’empreinte SHA-256 du CSV original est inchangée. Avertissements locaux ZeroMQ et TCP non bloquants. Aucun export final, commit ou push.

### Décisions à confirmer

Confirmer la disponibilité des trois variables avant le départ et la stratégie de remplacement avec l’équipe. Les désaccords entre genre et division restent intacts. Les modalités rares sont conservées. L’utilité du milieu de tranche pourra être étudiée ultérieurement. Les athlètes et compétitions peuvent se répéter entre les ensembles.

Le mode, les seuils et les catégories de l’encodeur proviennent exclusivement du Train. Les matrices peuvent être utilisées directement pour la modélisation.

## Partie 14 — Préparation de la classification

Les parties 1 à 13 sont validées. Le [notebook de classification](notebooks/03_Preprocessing_Classification.ipynb) reprend les deux fichiers de `data/intermediate/classification/` avec leur index d’origine. Le périmètre binaire concerne les partants ayant terminé ou abandonné. DNS, DQ et NC étaient déjà écartés en partie 12.

| Ensemble | Lignes × colonnes lues | Finisher (1) | DNF (0) | X brut | X encodé |
|---|---:|---:|---:|---:|---:|
| Train | 798 462 × 19 | 713 894 (89,41 %) | 84 568 (10,59 %) | 798 462 × 3 | 798 462 × 656 |
| Test | 199 767 × 19 | 178 813 (89,51 %) | 20 954 (10,49 %) | 199 767 × 3 | 199 767 × 656 |

Chaque cible contient un entier par inscription, sans absence ni imputation. Le Train compte 8,44 finishers pour un abandon. La règle « toujours Finisher » aurait une accuracy de 89,41 % sur le Train et 89,51 % sur le Test, avec un rappel DNF nul. Ce calcul théorique ne nécessite aucun modèle.

### Transformations et difficultés

- Seuls `Country`, `Gender` et `Division` entrent dans X. Temps, rangs, statut, identifiants, noms et liens sont écartés. Aucun nouveau découpage. Des athlètes et des compétitions peuvent figurer des deux côtés.
- Pays manquant pour 2 lignes du Train et aucune du Test. Mode recalculé sur le Train de classification, `United States`. Pour le genre (192 et 49 absences) et la division (25 et 11), utilisation de `Non renseigné` afin de ne pas inventer de profil. Aucun désaccord corrigé arbitrairement.
- Le Train passe de 570, 2 et 82 modalités à 570, 3 et 83. `OneHotEncoder(handle_unknown="ignore")` ajusté sur le Train uniquement. Dans le Test, 64 lignes présentent une modalité inconnue, dont 59 pour le pays et 5 pour la division. Seul le groupe d’indicateurs concerné vaut zéro. Aucune ligne perdue.
- Catégories rares ou ambiguës conservées. Ni IQR ni Z-score sur des catégories ou sur la cible binaire. Aucun âge ajouté. Les indicateurs creux et la cible restent binaires sans mise à l’échelle.

### Vérifications et suite

Le notebook compte 80 cellules, dont 67 cellules Python exécutées et 13 Markdown. Le premier noyau s’est arrêté sans diagnostic précis. Pour limiter la mémoire, les quatre colonnes de libellés ont été chargées au format catégoriel puis relues comme texte pour X et y. La seconde exécution complète dans un noyau neuf de `.venv` a réussi avec les threads de calcul limités à un pour cette exécution. Les avertissements locaux ZeroMQ et TCP n’ont pas bloqué le calcul.

Syntaxe Python et format du notebook validés. Deux diagrammes générés. Index uniques, alignés, sans chevauchement, effectifs conservés, cibles entières, aucune valeur manquante dans les entrées complétées ou encodées. Les matrices creuses ont les mêmes colonnes. Les modalités apprises correspondent à celles du Train seul. Les empreintes du CSV original et des six CSV intermédiaires sont inchangées. Seuls ce suivi et le notebook 03 ont été modifiés.

Confirmer avec l’équipe le scénario avant le départ, le périmètre binaire et le compromis entre abandons manqués et fausses alertes. Mesurer explicitement le rappel, la précision et le F1 des DNF avec `pos_label=0`. Pour ROC-AUC et Average Precision, utiliser l’indicateur d’abandon et le score DNF.

Les deux versions conservent les classes observées. Un éventuel rééquilibrage futur concernerait uniquement le Train. Le Test reste intact.

## Partie 15 — Préparation du classement

Les parties 1 à 14 sont validées. Le [notebook de classement](notebooks/04_Preprocessing_Ranking.ipynb) lit les deux fichiers de `data/intermediate/ranking/` avec leur index. Les finishers classés de la partie 12 sont conservés sans nouveau filtrage ni nouvelle séparation.

| Ensemble | Fichier lu | X brut | y | X encodé |
|---|---:|---:|---:|---:|
| Train | 712 182 × 19 | 712 182 × 3 | 712 182 | 712 182 × 603 |
| Test | 178 385 × 19 | 178 385 × 3 | 178 385 | 178 385 × 603 |

### Rang général

Les deux cibles sont numériques, sans valeur manquante, strictement positives et entières. Conversion de `float64` à `int64` sans arrondi, imputation ou normalisation. Le rang 1 est le meilleur.

| Minimum | Q1 | Médiane | Q3 | Maximum | Moyenne | Écart-type |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 383 | 795 | 1 293 | 2 766 | 877,76 | 590,75 |

L’histogramme et la boîte à moustaches portent sur le Train. L’IQR de 910 donne des bornes de −982 et 2 658, avec 168 dépassements. Le Z-score au-delà de trois écarts-types donne des bornes de −894,48 et 2 649,99, avec 191 dépassements, dont les 168 précédents. Seuls des grands rangs sont signalés. Les effectifs des épreuves diffèrent, donc aucune suppression, winsorisation ou modification des rangs.

### Préparation des entrées

- Seules `Country`, `Gender` et `Division` sont retenues. Les résultats futurs, les identifiants, les noms, les liens et le nombre final de classés sont écartés. Aucun âge déduit. Les incohérences entre genre et division sont conservées.
- Pour le pays, 2 absences dans le Train et aucune dans le Test. Le mode recalculé sur le Train du classement est `United States`. Les genres manquants (156 et 40) et les divisions manquantes (21 et 9) deviennent `Non renseigné`. Plus aucune absence dans les entrées complétées.
- Les modalités du Train passent de 528, 2 et 71 à 528, 3 et 72. Un nouvel encodeur `OneHotEncoder(handle_unknown="ignore")` est ajusté uniquement sur ce Train. Les 55 lignes du Test avec une catégorie inconnue (51 pays et 4 divisions) sont conservées. Les indicateurs concernés restent à zéro. Les matrices sont creuses, binaires et sans mise à l’échelle.

### Exécution et contrôles

Le notebook contient 86 cellules, dont 73 Python exécutées intégralement dans un noyau neuf de `.venv` et 13 Markdown. Pour limiter la mémoire, quatre colonnes répétitives sont lues au format catégoriel et les threads de calcul ont été limités à un pendant l’exécution. Aucun échec. Les avertissements locaux ZeroMQ et TCP sont restés non bloquants.

Syntaxe et format validés. Deux graphiques générés. Effectifs conformes, index uniques, alignés et disjoints entre Train et Test. Les rangs convertis correspondent aux valeurs originales. Les entrées brutes restent disponibles. Les 603 colonnes ont le même ordre dans les deux ensembles et les modalités apprises correspondent à celles du Train uniquement. Aucun manque dans les cibles et les matrices encodées. Les empreintes du CSV original, des six fichiers intermédiaires, des notebooks 01 à 03 et du README sont inchangées. Seuls le notebook 04 et ce suivi sont actualisés.

### Limites et décisions à confirmer

Le rang dépend du nombre et du niveau des concurrents. Une régression individuelle peut donner des valeurs négatives, décimales ou incompatibles entre participants. L’équipe doit confirmer le scénario avant le départ et le choix du rang brut. Pour étudier un rang relatif, il faudrait définir le dénominateur et disposer de la liste complète des classés. La taille finale ne pourra pas servir d’entrée avant le départ.

Les modèles et les métriques sont présentés dans le notebook. La MAE mesure l’écart moyen en places et Spearman complète cette mesure. Les inscriptions sont séparées, mais certains athlètes ou compétitions peuvent être communs.

## Partie 16 — Feature Engineering

On extrait des informations de `Division` pour faciliter l’apprentissage dans le scénario provisoire d’une prédiction avant le départ. Dans les notebooks de [régression](notebooks/02_Preprocessing_Regression.ipynb), [classification](notebooks/03_Preprocessing_Classification.ipynb) et [classement](notebooks/04_Preprocessing_Ranking.ipynb), exécuter les cellules dans l’ordre, un notebook à la fois pour limiter la mémoire.

La référence conserve `Country`, `Gender` et `Division`. La version enrichie ajoute `Age_mid`, `Is_professional` et `Is_relay`. Deux indicateurs supplémentaires signalent les informations manquantes lors de la préparation. Les matrices de référence restent disponibles sous `X_train_encode` et `X_test_encode`, les matrices enrichies sous `X_train_encode_enrichi` et `X_test_encode_enrichi`.

| Problématique | Lignes Train / Test | Entrées brutes de référence → enrichies | Colonnes encodées de référence → enrichies | Âge absent Train / Test | Division incertaine Train / Test |
|---|---:|---:|---:|---:|---:|
| Régression | 711 846 / 178 308 | 3 → 6 | 603 → 608 | 15 045 / 3 774 | 3 986 / 970 |
| Classification | 798 462 / 199 767 | 3 → 6 | 656 → 661 | 19 536 / 4 854 | 5 005 / 1 237 |
| Classement | 712 182 / 178 385 | 3 → 6 | 603 → 608 | 15 062 / 3 778 | 3 988 / 971 |

Les versions partagent le même découpage. Définir les comparaisons avant l’évaluation finale et éviter d’utiliser le Test pour ajuster les paramètres. Aucun gain prédictif n’est établi.

### Extraction et choix des variables

Les tranches fermées M ou F avec deux bornes numériques fournissent `Age_min`, `Age_max`, `Age_mid` et `Age_group`. Ces quatre colonnes ont les mêmes absences, indiquées dans le tableau. Les corrélations entre bornes et milieu dépassent 0,999 dans les trois Train. Seul le milieu est retenu comme valeur ordonnée. Il ne décrit pas l’âge réel. Les bornes et la tranche sans préfixe restent disponibles pour l’analyse. Les tranches larges comme 70–99 et les petits groupes limitent les comparaisons.

Seuls MPRO et FPRO identifient la division professionnelle. RELAY, FRELAY et MRELAY identifient les relais. Ces indicateurs décrivent la catégorie d’inscription. Les tranches M et F reconnues donnent deux zéros. Les autres libellés, y compris les formats incomplets et les codes ambigus, gardent deux absences dans les entrées brutes. Aucun rapprochement approximatif. Les colonnes redécrivent la division, sans ajouter une information indépendante.

La médiane de `Age_mid` recalculée sur chaque Train est de 42 ans. Les absences sont remplacées par cette médiane et signalées par `Age_absent`. Les deux indicateurs inconnus sont complétés par zéro avec `Division_incertaine` à 1. Leurs absences coïncident exactement. On distingue ainsi les zéros confirmés des valeurs de remplacement. Seul le milieu est standardisé avec `StandardScaler` ajusté sur le Train. Le bloc catégoriel conserve le mode du pays, la modalité « Non renseigné » pour les genres et divisions absents et le One-Hot Encoding de référence ajusté sur le Train de chaque objectif.

### Associations observées sur les Train

**Régression** — La corrélation de Spearman entre le milieu de tranche et le temps total est faible (0,186). Le temps médian passe de 43 766 secondes chez les 30–34 ans à 50 305 chez les 60–64 ans.

Les 10 901 inscriptions professionnelles ont une médiane de 33 240 secondes contre 45 291 pour le groupe codé 0. Pour les 158 relais, la médiane est de 40 664,5 secondes contre 45 150 hors relais connus.

**Classification** — La proportion de DNF passe de 8,15 % chez les 25–29 ans à 19,10 % chez les 60–64 ans. Le taux de 100 % chez les 85–89 ans repose sur une seule inscription.

Parmi les 14 340 inscriptions professionnelles, 23,68 % se terminent par un abandon, contre 10,29 % pour le groupe codé 0. Pour les 191 relais, la part de DNF est de 17,28 % contre 10,53 % pour le groupe codé 0.

**Classement** — Le milieu de tranche et le rang ont une faible corrélation de Spearman (0,173). Le rang médian est de 675 chez les 30–34 ans et de 1 134 chez les 60–64 ans.

Les 10 916 inscriptions professionnelles ont un rang médian de 24 contre 807 pour le groupe codé 0. Pour les 158 relais, le rang médian est de 516 contre 794 pour le groupe codé 0. Le rang dépend aussi de la taille et du niveau de chaque compétition.

Ces associations ne démontrent aucun lien causal. Les résultats sportifs ne participent pas à la construction des entrées. Les cibles du Test ne guident aucun choix.

### Exécution et vérifications

Les trois notebooks ont été exécutés intégralement dans des noyaux indépendants de `.venv`. Ajout de 69 cellules par notebook (60 Python et 9 Markdown), soit 149, 149 et 155 cellules au total. Les cellules et sorties antérieures ont été conservées. La première exécution du classement a manqué de mémoire pendant la concaténation. La conversion des nouveaux blocs au format creux CSR avant assemblage a permis de terminer la seconde exécution. Les avertissements locaux de Jupyter sur ZeroMQ et TCP ont été non bloquants.

Vérifications effectuées sur les six ensembles avec contrôle des types, des effectifs, des index uniques et alignés, de la séparation des index Train et Test, des indicateurs binaires, des cibles et des dimensions. Aucune valeur manquante ou infinie dans les matrices finales en mémoire. Les colonnes de référence sont identiques dans les matrices enrichies. Les bornes sont cohérentes et aucune cible n’a été modifiée. Les empreintes du CSV original, des six fichiers intermédiaires et du notebook EDA sont inchangées. Syntaxe et format des trois notebooks validés.

Fichiers modifiés uniquement dans les notebooks 02 à 04, `README.md` et `SUIVI_MACHINE_LEARNING.md`. Aucune validation croisée, modélisation ou livraison de données réalisée. L’équipe devra confirmer le scénario avant départ. Le protocole final est décrit en partie 17.

## Partie 17 — Validation et export

Le projet abandonne définitivement la validation croisée. Seul le découpage aléatoire commun de la partie 11 est utilisé (`test_size=0.2`, `random_state=42`). Aucune nouvelle séparation. Les versions `baseline` et `enriched` ont exactement les mêmes lignes, dans le même ordre, avec les mêmes cibles.

### Charger les données depuis la racine du projet

Choisir un objectif et une version. Garder les six fichiers du même dossier ensemble.

```python
from pathlib import Path
import pandas as pd
from scipy.sparse import load_npz

objectif = "regression"
version = "baseline"
dossier = Path("data/processed") / objectif / version
cibles = {"regression": "overallTime", "classification": "finishStatus", "ranking": "overallRank"}
cible = cibles[objectif]

X_train = load_npz(dossier / "X_train.npz")
X_test = load_npz(dossier / "X_test.npz")
y_train = pd.read_csv(dossier / "y_train.csv", index_col="index")[cible]
y_test = pd.read_csv(dossier / "y_test.csv", index_col="index")[cible]
noms = pd.read_csv(dossier / "feature_names.csv")["feature"]
```

Les lignes de X suivent l’ordre des CSV. La ligne de position `i` de X correspond à `y_train.iloc[i]` pour le Train et à `y_test.iloc[i]` pour le Test. L’index est réservé à la traçabilité. Ne pas trier y séparément. Les matrices sont déjà préparées. Conserver leur format creux et entraîner les modèles sur le Train uniquement. Définir les choix avant de consulter le Test et le réserver à l’évaluation finale.

- `regression` contient des temps strictement positifs en secondes.
- `classification` code Finisher par 1 et DNF par 0. Le Train compte 713 894 finishers et 84 568 DNF (89,41 % et 10,59 %). Le Test en compte respectivement 178 813 et 20 954 (89,51 % et 10,49 %). Évaluer explicitement les abandons.
- `ranking` contient des rangs entiers strictement positifs. La première place vaut 1.

### Inventaire des 36 fichiers

Chaque case indique les dimensions puis la taille exacte en octets après le point médian. Les deux CSV de cibles contiennent chacun une colonne cible et un index séparé. La colonne Noms décrit `feature_names.csv` dans l’ordre des colonnes de X. La dernière colonne indique la taille de `preprocessing.joblib`.

| Dossier dans `data/processed/` | X Train | X Test | y Train | y Test | Noms | Joblib |
|---|---:|---:|---:|---:|---:|---:|
| `regression/baseline` | 711 846 × 603 · 2 390 022 | 178 308 × 603 · 600 162 | 711 846 × 1 · 11 379 654 | 178 308 × 1 · 2 850 653 | 603 × 1 · 10 800 | 20 223 |
| `regression/enriched` | 711 846 × 608 · 2 972 555 | 178 308 × 608 · 763 324 | 711 846 × 1 · 11 379 654 | 178 308 × 1 · 2 850 653 | 608 × 1 · 10 881 | 21 164 |
| `classification/baseline` | 798 462 × 656 · 2 721 394 | 199 767 × 656 · 682 290 | 798 462 × 1 · 7 971 055 | 199 767 × 1 · 1 994 433 | 656 × 1 · 11 755 | 21 840 |
| `classification/enriched` | 798 462 × 661 · 3 372 377 | 199 767 × 661 · 862 517 | 798 462 × 1 · 7 971 055 | 199 767 × 1 · 1 994 433 | 661 × 1 · 11 836 | 22 780 |
| `ranking/baseline` | 712 182 × 603 · 2 391 172 | 178 385 × 603 · 600 455 | 712 182 × 1 · 8 761 468 | 178 385 × 1 · 2 194 768 | 603 × 1 · 10 800 | 20 223 |
| `ranking/enriched` | 712 182 × 608 · 2 973 069 | 178 385 × 608 · 762 982 | 712 182 × 1 · 8 761 468 | 178 385 × 1 · 2 194 768 | 608 × 1 · 10 881 | 21 164 |

Volume total de **91 590 728 octets**. Ces tailles correspondent à cette exécution et peuvent varier avec les versions des bibliothèques.

### Préparer de nouvelles inscriptions uniquement

Les Joblib contiennent les règles de nettoyage des libellés, les remplacements, l’encodeur ajusté et l’ordre des colonnes. La version enrichie ajoute les règles de division, la médiane d’âge et le scaler. Utiliser le module [ironman_preparation.py](notebooks/ironman_preparation.py) livré avec les notebooks et l’environnement du projet. Charger uniquement des fichiers Joblib de confiance.

```python
import joblib
from notebooks.ironman_preparation import transformer

parametres = joblib.load(dossier / "preprocessing.joblib")
inscriptions = pd.DataFrame({"Country": ["France"], "Gender": ["Male"], "Division": ["M35-39"]})
X_nouveau = transformer(inscriptions, parametres)
```

### Contrôles et limites

Les 36 fichiers ont été relus. Les dimensions, les valeurs, les index, les noms et l’ordre des colonnes correspondent aux données avant export. Les six objets rechargés ont reproduit exactement les matrices Train et Test par blocs de 15 000 lignes. Les cibles et matrices sont complètes et finies. Les index Train et Test sont disjoints pour chaque objectif.

Seuls Country, Gender et Division et leurs dérivés servent d’entrées. Le mode, les modalités et les paramètres du milieu de tranche proviennent du Train. L’encodage accepte les catégories inconnues. Seul le milieu de tranche de la version enrichie est standardisé. L’hypothèse de disponibilité avant le départ doit être confirmée. Le milieu de tranche ne donne pas l’âge réel. Les résultats sportifs et les identifiants ne sont pas utilisés dans X.

Un athlète ou une compétition peut apparaître dans les deux ensembles. Le Test mesure donc la généralisation à d’autres inscriptions sans garantir des compétitions ou des athlètes inédits. La régression et le classement concernent uniquement les finishers avec cible valide. La classification exclut DNS, DQ et NC. Un seul découpage ne mesure pas la variabilité entre tirages. Aucun modèle n’a été entraîné et aucun gain de la version enrichie n’est établi.

### Reproduire les exports

Avec les CSV intermédiaires en place, ouvrir les notebooks 02, 03 et 04 depuis `notebooks/` avec `.venv`, un noyau à la fois. Si la partie 16 est déjà en mémoire, exécuter seulement la section 17. Dans un noyau neuf, exécuter les cellules précédentes du notebook concerné pour retrouver les matrices. La partie 17 remplace les six fichiers de chaque version de cet objectif. Il est inutile de relancer le notebook EDA. Les utilisateurs des matrices exportées peuvent passer directement au chargement.

Une première lecture des 19 colonnes a dépassé la mémoire disponible. Pour cette exécution ciblée, seules les colonnes index, Country, Gender, Division et la cible ont été chargées pour chaque objectif. Les cellules de calcul nécessaires ont été rejouées dans des noyaux indépendants de `.venv` avec un seul thread de calcul et un assemblage creux CSR. La validation complète des fichiers a été effectuée hors des notebooks, en complément des exemples de relecture. Les données originales et intermédiaires sont restées intactes.

### Bilan de réalisation

Les notebooks 02 à 04 contiennent respectivement 174, 175 et 181 cellules. Le texte des anciennes consignes de modélisation a été actualisé et le renvoi à la partie 17 a été corrigé dans le notebook EDA. Les cellules Python et résultats précédemment validés restent inchangés. Le module de transformation, le README, ce suivi et les règles Git accompagnent les exports. Les avertissements locaux Jupyter liés à ZeroMQ et TCP n’ont pas bloqué l’exécution.

Les règles de `.gitignore` ont été testées dans un dépôt temporaire isolé car ce dossier de projet ne contient pas de dépôt Git. Les 36 chemins générés sont exclus. Les notebooks et le module Python restent disponibles pour le suivi. Aucun commit ni push.

## Partie 18 — Documentation et livraison

Les 18 parties de la feuille de route sont réalisées. Les parties 1 à 17 sont validées. La mission d’analyse exploratoire et de préparation des données est terminée et attend la validation finale.

### Bilan des 18 parties

| Parties | Travail réalisé | Résultat |
|---|---|---|
| 1 à 4 | Acquisition, environnement, compréhension des colonnes, définition des cibles | 1 096 719 inscriptions, 19 colonnes et 587 compétitions |
| 5 à 9 | Audit qualité, analyses univariée, bivariée et multivariée, synthèse | 529 970 identifiants d’athlètes distincts renseignés. Les corrélations de Spearman du vélo et de la course à pied avec le temps total avoisinent 0,89. Sur 864 283 lignes comparables, 1 809 totaux sont inférieurs à la somme des disciplines. |
| 10 | Nettoyage structurel | 12 doublons exacts retirés dans une copie. Durées en secondes, libellés harmonisés. Aucune suppression automatique des extrêmes. |
| 11 et 12 | Découpage commun puis populations spécifiques | 877 365 lignes Train et 219 342 Test avant les filtres. Un seul tirage 80/20 avec `random_state=42`. Aucune cible imputée. |
| 13 à 15 | Préparation du temps, du statut et du rang | Pays complété par le mode du Train, genre et division par « Non renseigné ». Encodage One-Hot ajusté sur chaque Train. |
| 16 | Feature Engineering | Milieu de tranche standardisé, indicateurs professionnel et relais, témoins d’âge absent et de division incertaine. La médiane calculée séparément sur chaque Train vaut 42. |
| 17 | Validation et export | Six dossiers, 36 fichiers et 91 590 728 octets de données préparées. Index et cibles identiques entre versions. |
| 18 | Guides, conditionnement et vérification | Documentation à jour, 40 fichiers dans l’archive et exemples testés après extraction. |

### Données livrées

| Objectif | Lignes Train / Test | Colonnes baseline / enriched | Cible |
|---|---:|---:|---|
| Régression | 711 846 / 178 308 | 603 / 608 | `overallTime` en secondes |
| Classification | 798 462 / 199 767 | 656 / 661 | `finishStatus`, Finisher = 1 et DNF = 0 |
| Classement | 712 182 / 178 385 | 603 / 608 | `overallRank`, première place = 1 |

Le [README](README.md) présente la démarche et l’installation. Le [guide](GUIDE_MODELISATION.md) donne trois exemples de chargement indépendants et les métriques adaptées. Le ZIP contient ces deux documents, `requirements.txt`, `notebooks/ironman_preparation.py` et les 36 fichiers détaillés en partie 17. Les notebooks restent dans le projet complet.

- Archive locale de **43 245 858 octets**, exclue de Git. Aucun fichier brut, intermédiaire, temporaire, environnement virtuel ou champ nominatif d’athlète livré. Les index de traçabilité sont conservés. Limiter la diffusion à l’équipe.
- SHA-256 de l’archive `0da18968190cf48bd598edb6862846eb89574d595d5f6cac4ed69c7e443cca8f`.
- Vérification de la liste exacte des chemins, de l’intégrité CRC et des empreintes des 40 fichiers après extraction. Les exemples ont été exécutés depuis le dossier extrait pour les deux versions. Les règles Git ont été vérifiées dans un dépôt temporaire.
- Les 12 matrices ont été comparées par blocs aux transformations des entrées intermédiaires avec les six Joblib existants. Les valeurs, dimensions, noms des colonnes, cibles et index correspondent. Les empreintes du CSV original, des intermédiaires, des quatre notebooks, du module, des dépendances et des 36 exports sont inchangées.

### Limites et suite pour les collègues

Confirmer la disponibilité de Country, Gender et Division avant le départ. Les entrées sont limitées et le milieu de tranche n’est pas un âge réel. L’association avec les cibles ne prouve aucun gain prédictif. Le rang dépend de la taille et du niveau de chaque course. Seuls les finishers avec une cible valide entrent dans les régressions. Les DNF ne représentent que 10,59 % du Train de classification, dont DNS, DQ et NC sont exclus. Certains athlètes et certaines courses se retrouvent des deux côtés du découpage unique.

Après validation finale, transmettre l’archive à l’équipe. Les collègues pourront charger les matrices sans refaire le preprocessing. Fixer les mêmes observations, modèles, paramètres et métriques pour les deux versions. En cas de réglage, utiliser uniquement une portion réservée du Train. Garder le Test pour l’évaluation finale, sans validation croisée. Aucun modèle entraîné, aucun commit ni push effectué pendant cette mission.

## Historique des travaux et décisions remplacées

### Décision de la partie 17

Les parties 12 à 16 prévoyaient initialement une validation croisée par KFold pour le temps et le rang et par StratifiedKFold pour le statut, avec réajustement des transformations dans chaque fold. L’équipe a abandonné cette proposition avant toute exécution. Seul le Train/Test commun s’applique désormais.


Les numéros de cellules, états intermédiaires et consignes ci-dessous décrivent les versions précédentes. Seule la feuille de route de 18 parties en tête de fichier s’applique aujourd’hui.

### Fichiers créés ou modifiés en partie 2

Création de `.venv/`, des dossiers `notebooks/`, `src/` et `figures/`, du notebook, des quatre fichiers à la racine et des quatre marqueurs `.gitkeep` visibles dans l’arborescence. Les deux dossiers de données existaient déjà. Aucun fichier préexistant modifié.

### Commandes exécutées

Principales commandes PowerShell depuis la racine du projet.

```powershell
Get-ChildItem -Force -Recurse | Select-Object FullName,Length
git status --short --branch
git --version
python --version
py -0p
& "$HOME\anaconda3\python.exe" --version
uv python list --only-installed
uv --version
uv venv --python 3.12.16 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt --link-mode copy
New-Item -ItemType Directory -Path notebooks,src,figures
New-Item -ItemType File -Path data/raw/.gitkeep,data/processed/.gitkeep,src/.gitkeep,figures/.gitkeep
.\.venv\Scripts\python.exe --version
uv pip check --python .venv\Scripts\python.exe
```

Création de requirements.txt avec New-Item et des autres fichiers texte et JSON avec apply_patch. Tests Python transmis sur l’entrée standard de `.\.venv\Scripts\python.exe`. Vérification de la syntaxe avec ast, validation avec nbformat et exécution en mémoire avec nbclient depuis notebooks, en plaçant .venv\Scripts en tête du PATH du processus. Contrôle supplémentaire en mémoire avec `assert apercu.shape == (5, 19)`.

### Résultats réels des vérifications

- Au départ, seuls data/raw/results.csv et les dossiers data, raw et processed étaient présents. Aucun environnement local.
- 111 paquets installés, tous compatibles selon uv pip check. Versions vérifiées et imports réussis pour pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, seaborn 0.13.2, scipy 1.18.1, scikit-learn 1.10.0, jupyter 1.1.1, ipykernel 7.4.0 et joblib 1.6.0.
- Chemin vérifié depuis la racine et depuis notebooks. Taille confirmée de 237 902 717 octets.
- Notebook valide et exécuté avec le Python de .venv, code de sortie 0. Lecture avec `pd.read_csv(chemin_csv, nrows=5)` donnant 5 lignes et les 19 colonnes de la section 6 dans le même ordre. Nombre total de lignes inconnu.

### Problèmes rencontrés et solutions

- La commande python pointe vers le Microsoft Store et py est absent. Anaconda dispose de Python 3.14.6. Utilisation du Python 3.12.16 déjà disponible via uv pour isoler le projet.
- Git indique que le dossier ne fait pas partie d’un dépôt. Le fichier .gitignore est prêt, son effet reste à vérifier une fois le dépôt initialisé. Aucun git init, commit ou push.
- uv a corrigé automatiquement des contraintes de version avec une virgule finale et relancé certains téléchargements. L’installation a abouti.
- Pendant le test, ZeroMQ a signalé le recours à un thread supplémentaire sous Windows et le noyau a signalé un transport TCP non chiffré. Le test local a réussi sans masquer les avertissements.

### Décisions techniques

Utiliser un environnement isolé et des chemins relatifs pour faciliter la reprise sous VS Code. Exclure tous les CSV des deux dossiers de données pour éviter le suivi de gros fichiers. Conserver les dossiers avec .gitkeep. Garder le notebook sans sorties enregistrées pour éviter de publier les informations des cinq athlètes. Les versions testées sont consignées ici, les dépendances directes restent sans version imposée dans requirements.txt.

### Consigne de reprise après la partie 2 (historique, réalisée)

La validation de la partie 2 a précédé le chargement complet de la partie 3.


### Partie 3 — Chargement et compréhension des données (version initiale, historique)

Les parties 1 et 2 sont validées. Partie 3 terminée le 19 décembre 2026, en attente de validation. Seuls ce suivi et le notebook ont changé.

### Cellules ajoutées au notebook

Les six cellules initiales sont conservées. L’ancienne sortie de l’aperçu contenait des noms et liens personnels. Elle a été effacée sans toucher au code. Si la cellule 6 est réexécutée, effacer sa sortie avant publication. Les nouveaux aperçus limitent les colonnes affichées, sans modifier df_raw.

| Cellules | Contenu |
| --- | --- |
| 7–9 | 3.1 Contrôle mémoire, lecture complète avec pd.read_csv(chemin_csv), chronométrage et mémoire profonde |
| 10–12 | 3.2 Unité d’observation, head et tail |
| 13–14 | 3.3 shape et contrôle des 19 en-têtes |
| 15–19 | 3.4 columns, info, dtypes et explication des types |
| 20–21 | 3.5 select_dtypes pour les nombres et les chaînes |
| 22–23 | 3.6 describe et explication des huit indicateurs |
| 24 | 3.7 Synthèse et questions ouvertes |

### Mesures et observations

- **1 096 719 lignes × 19 colonnes**. Une observation associe un athlète à une course. Le nombre de personnes distinctes reste à examiner.
- Lecture complète en **8,78 s** avec perf_counter. Estimation de df_raw avec index et texte via memory_usage(deep=True) de **824 739 130 octets (786,53 Mio)**. Ce chiffre ne mesure pas le pic de RAM. La mesure simple de info() affiche 159,0 MB.
- Les 19 en-têtes concordent dans l’ordre de la section 6. Pandas 3.1.2 identifie les types suivants.

| Type | Nombre | Colonnes |
| --- | --- | --- |
| int64 | 2 | bib, raceID |
| float64 | 6 | divisionRank, overallRank, swimRank, bikeRank, runRank, athleteID |
| str | 11 | Name, athleteLink, Country, Gender, Division, divLink, overallTime, swimTime, bikeTime, runTime, finishStatus |

Les durées présentent des écritures à deux et trois composantes. Les cinq dernières lignes affichent DNF et un temps total absent. info() indique 890 912 temps totaux et 897 773 classements généraux renseignés. Les identifiants numériques et les dossards ne mesurent pas une performance. Le résumé des huit colonnes numériques sert uniquement au diagnostic préliminaire. Aucun choix de nettoyage ou de sélection avant l’EDA sur le Train.

### Exécution, difficultés et vérifications

- Vérification préalable par psutil (déjà installé avec ipykernel) et Get-CimInstance sous Windows. RAM disponible limitée à 524,0 Mio juste avant lecture. Marge d’engagement de 2 173,0 Mio, supérieure au seuil indicatif de huit fois la taille du CSV. Le chargement a réussi sans découpage ni retrait de lignes. En cas de mémoire insuffisante, libérer de la mémoire ou utiliser une machine mieux équipée.
- L’ancien noyau enregistré indiquait base (3.14.6). Exécution via nbclient avec le dossier Scripts de .venv en tête du PATH, contrôle de sys.executable et mise à jour des métadonnées. Les identifiants automatiques des nouvelles cellules étaient incompatibles avec le format 4.4. Retrait de ces seuls champs de métadonnées et validation nbformat réussie.
- Les 14 cellules Python ont été exécutées sans erreur. Avertissements Windows ZeroMQ et TCP non chiffré identiques à la partie 2, sans filtrage. Les deux listes de select_dtypes couvrent les 19 colonnes. Vérification de l’absence des liens d’athlètes enregistrés.
- Empreinte SHA-256 identique avant et après lecture (Get-FileHash puis hashlib.file_digest). CSV intact. Aucune transformation de df_raw, aucune cible fixée, aucun modèle, commit ou push.

### Révision des parties 2 et 3 — version antérieure à la réorganisation

Le notebook simplifié contient 29 cellules dont 17 de code. Les cellules 1 à 8 préparent les imports, les affichages et la lecture de cinq lignes. Les cellules 9 à 29 couvrent la partie 3.

- Lecture directe avec `df = pd.read_csv("../data/raw/results.csv")`. Le chemin suppose que le répertoire de travail est `notebooks/`. L’aperçu initial affiche uniquement ses dimensions. Les deux extraits de df affichent sept colonnes sans noms ni liens.
- Retrait de psutil, subprocess, PowerShell, perf_counter et des vérifications conditionnelles dans le notebook. Le temps de 8,78 s reste une mesure historique. La mémoire est estimée avec Pandas.
- Exécution complète réussie sous Python 3.12.16 de .venv avec nbclient. Format validé avec nbformat. Les avertissements ZeroMQ sous Windows et TCP non chiffré restent non bloquants. Empreinte SHA-256 du CSV inchangée.
- Contrôles hors notebook réussis sur les 1 096 719 lignes, les 19 en-têtes dans l’ordre attendu, les 8 colonnes numériques et 11 textuelles, les aperçus et les valeurs commentées. Mémoire estimée de 786,53 Mio. Temps total renseigné pour 890 912 lignes et médiane de overallRank égale à 801 parmi les valeurs présentes.
- Aucun nettoyage ni choix de cible. Partie 3 en attente de validation.

### Fin de partie 3 (historique)

La validation de la partie 3 a permis de commencer le dictionnaire et la définition des trois cibles.

### Évolution de la préparation des données

Le premier plan de 14 parties prévoyait des transformations communes. Le plan suivant de 16 parties plaçait la séparation avant l’EDA et prévoyait des préparations distinctes après sa synthèse. Ces deux plans ont été remplacés. Le renommage de `01_EDA_Preprocessing.ipynb` en `01_EDA.ipynb` reste validé.

### Vérifications et cellules ajoutées

- Cellule 30 pour le dictionnaire, 31 à 33 pour le temps et l’introduction du statut, 34 à 36 pour les statuts et l’introduction du rang, 37 et 38 pour le rang, 39 pour les risques de fuite, 40 pour la préparation et les fichiers prévus.
- Les 29 cellules existantes sont conservées. Les 4 nouvelles commandes Pandas sont deux head(10), unique() et value_counts(dropna=False). Les 7 autres cellules ajoutées sont en Markdown.
- Exécution des 21 cellules de code avec nbclient sous .venv depuis notebooks/. Les 19 types correspondent à df.dtypes. Dimensions inchangées (1 096 719 × 19), somme des cinq effectifs vérifiée. Empreinte SHA-256 du CSV inchangée. Les avertissements ZeroMQ et TCP déjà documentés sont réapparus sans bloquer le test.
- Confirmer avec l’équipe le moment de prédiction et le traitement de DNS, DQ et NC. Aucun filtrage, encodage, calcul de rang relatif, export ou entraînement effectué.

### Vérification de la révision

Les 40 cellules sont conservées. Les compléments portent sur les cellules Markdown 31, 33, 39 et 40. La section 20 conserve le dictionnaire, les effectifs, les risques de fuite et les livrables prévus. L’équipe doit encore confirmer la prédiction avant le départ et la population de classification, notamment le traitement de DNS, DQ et NC.

Les 21 cellules Python ont été réexécutées dans .venv depuis notebooks/. Les quatre sorties de la partie 4 sont identiques à celles enregistrées. Les 19 types correspondent au dictionnaire et les cinq effectifs sont confirmés sur 1 096 719 lignes. L’empreinte SHA-256 du CSV est inchangée. Les avertissements Jupyter déjà signalés restent sans effet sur les résultats.

### Comparaison historique des méthodes de séparation

| Méthode | Unité tirée au hasard | Avantage | Limite |
|---|---|---|---|
| `train_test_split` | Ligne | Simple, avec une proportion de lignes proche de celle demandée | Un même athlète ou une même course peut apparaître des deux côtés. |
| `GroupShuffleSplit` avec `athleteID` | Athlète identifié | Toutes les lignes d’un identifiant restent ensemble. On évalue le modèle sur de nouveaux athlètes identifiés. | Il faut décider du traitement des identifiants absents. Des courses peuvent être communes aux deux ensembles. |
| `GroupShuffleSplit` avec `raceID` | Compétition | On évalue le modèle sur des courses absentes du Train. Tous les codes de course sont renseignés. | Un même athlète peut figurer des deux côtés. Les courses ont des effectifs différents. |

L’ancienne proposition par athlète réservait environ 20 % des groupes au Test avec une graine de 42. Les identifiants manquants empêchaient de garantir la séparation des personnes. Cette proposition a été abandonnée sans exécution. Les effectifs et les interprétations restent disponibles en partie 3.

### Cellules et vérifications

Dans notebooks/01_EDA.ipynb, les cellules 41 à 51 présentent les objectifs, les six commandes Pandas et leurs interprétations. La cellule 52 compare les méthodes. La cellule 53 contient la proposition et le code en Markdown uniquement.

- Les 40 cellules initiales sont inchangées. Validation du format et exécution des 27 cellules Python avec .venv depuis notebooks/. Les avertissements Jupyter ZeroMQ et TCP déjà signalés n’ont pas empêché l’exécution.
- df conserve 1 096 719 lignes et 19 colonnes. Empreinte SHA-256 de results.csv inchangée. Aucune modification des données et aucune création de df_train ou df_test.
- Fichiers modifiés uniquement dans le projet — notebooks/01_EDA.ipynb et SUIVI_MACHINE_LEARNING.md.
