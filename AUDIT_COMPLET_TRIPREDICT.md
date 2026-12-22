# TriPredict — Audit technique du projet Ironman

**État au 22 décembre 2026 · branche Othmane · commit 2083080 · audit en lecture seule**

## 1. Diagnostic et périmètre

TriPredict est un projet académique de cinq étudiants de l’EMSI. À partir des informations d’inscription à un triathlon longue distance, l’équipe veut estimer le temps total, détecter un risque d’abandon et prédire une place au général. Othmane a préparé les données. Les sources et CSV attribuent six candidats à Aimad et six à Amine. Les contributions techniques des autres membres ne sont pas identifiables à partir des noms de branches seuls.

**Décision recommandée — suspendre la comparaison finale et le branchement des modèles sur les exports locaux.** Les prédicteurs et les matrices appartiennent à deux préparations différentes. Les douze largeurs sont incompatibles. La démo illustre une voie d’inférence sur profil, mais elle ne valide pas les scores finaux. Aucun classement des modèles sur le Test indépendant n’est disponible.

### Mode de lecture

- **Enregistré** désigne une sortie de notebook ou un CSV. Les cellules sont numérotées à partir de 1, Markdown compris. 05–10 renvoient aux noms complets ci-dessous. B signifie baseline et E enriched.
- **Contrôlé** désigne une opération exécutée pendant l’audit sur les fichiers actuels. Lecture des cellules et sorties, compilation du code sans exécuter les notebooks, inspection des historiques Git locaux, CRC et comparaison de fichiers, contrôles de données, prédictions sur quatre profils synthétiques lorsque le chargement était possible. Aucun apprentissage, aucune évaluation prédictive sur le Test, aucun export régénéré.
- **Déduit** signale un calcul arithmétique ou une inférence documentée. Les résultats CSV n’ont pas été reproduits par entraînement. « Non disponible » signale une preuve absente. Les décimales peuvent être arrondies.
- `Train commun` désigne les 80 % de la partie 11. `Train spécifique` est le sous-ensemble d’un objectif. `Fit` et `Val` sont les deux portions internes utilisées par les modélisateurs. `Test` désigne exclusivement les observations mises de côté en partie 11. Les scores de Val ne sont pas des scores Test.

### État Git et contenu utile

Arbre de travail initial propre. Références locales et distantes mémorisées, sans synchronisation réseau.

| Référence | Commit | Lecture |
|---|---|---|
| Othmane, active | 2083080 | Même commit que origin/main, fusion de la PR 5 |
| main | f149701 | Neuf commits derrière origin/main. Un changement vers main local ferait disparaître les ajouts récents de la vue courante. |
| Aimad, Amine, Obaid, Yassine | f149701 | Branches locales initiales |
| origin/main | 2083080 | Historique intégré |
| origin/Othmane | 2a20638 | Préparation initiale |
| origin/Aimad, origin/Amine, origin/Obaid, origin/Yassine | f149701 | Ces références ne décrivent pas le contenu fusionné |

Le journal montre notamment `b158017` (travaux d’Aimad), `ac1b6af` (résultats d’Amine), `59bea91` (six modèles d’Aimad, schémas, objets de préparation et démo). Les références locales ne prouvent pas l’état actuel du serveur.

```text
Ironman-ML/
├── README.md, SUIVI_MACHINE_LEARNING.md
├── GUIDE_MODELISATION.md, GUIDE_INFERENCE.md
├── requirements.txt, requirements_inference.txt, .gitignore
├── Ironman_Data_Processed.zip
├── data/
│   ├── raw/results.csv
│   ├── intermediate/{regression,classification,ranking}/{train,test}.csv
│   └── processed/{regression,classification,ranking}/{baseline,enriched}/
│       ├── X_train.npz, X_test.npz
│       ├── y_train.csv, y_test.csv
│       └── feature_names.csv, preprocessing.joblib
├── notebooks/   11 notebooks et ironman_preparation.py
├── models/{regression,classification,ranking}/   12 Joblib
├── results/{regression,classification,ranking}/  12 CSV
├── figures/{regression,classification,ranking}/  39 PNG
└── src/         emplacement vide hors .gitkeep
```

Les accolades développent les chemins réellement présents. Les fichiers techniques .gitkeep sont sans logique applicative. Le détail des figures, modèles et résultats est donné plus loin. L’archive locale de 43 245 858 octets contient 36 exports, README, guide de modélisation, requirements et module de préparation. Aucun prédicteur dans ce ZIP. Les données nominatives brutes et intermédiaires ne doivent pas être exposées par l’application.

| Fichier sous notebooks/ | Rôle | Cellules Python avec compteur / total Python |
|---|---|---:|
| `01_EDA.ipynb` | Compréhension, EDA, nettoyage, séparation et CSV intermédiaires | 219 / 219 |
| `02_Preprocessing_Regression.ipynb` | Préparation et export du temps | 144 / 144 |
| `03_Preprocessing_Classification.ipynb` | Préparation et export du statut | 148 / 148 |
| `04_Preprocessing_Ranking.ipynb` | Préparation et export du rang | 154 / 154 |
| `05_Regression_RandomForest.ipynb` | Aimad · forêt du temps | 16 / 16 |
| `06_Regression_XGBoost.ipynb` | Amine · XGBoost du temps | 0 / 15 |
| `07_Classification_LogisticRegression.ipynb` | Aimad · logistique DNF | 16 / 16 |
| `08_Classification_RandomForest.ipynb` | Amine · forêt DNF | 0 / 14 |
| `09_Ranking_XGBoost.ipynb` | Aimad · XGBoost du rang | 16 / 16 |
| `10_Ranking_LinearRegression.ipynb` | Amine · régression linéaire du rang | 0 / 14 |
| `Demo_Aimad.ipynb` | Profils synthétiques et validation optionnelle des six modèles d’Aimad | 2 / 4 |

Les cellules Python compilent et aucune sortie de type erreur n’est conservée. Un compteur absent ne prouve pas qu’un calcul n’a jamais été fait. Pour 06, 08 et 10, seules les conclusions Markdown, les CSV, les modèles et les PNG documentent les résultats. La démo garde les sorties 2 et 4, mais pas 6 et 8.

`notebooks/ironman_preparation.py` est l’unique module métier Python autonome. Sa fonction `transformer(donnees, preparation)` applique le nettoyage des trois libellés, les remplacements, l’encodeur et éventuellement les cinq ajouts, sans fit. `README.md` et `GUIDE_MODELISATION.md` décrivent la livraison d’Othmane. `SUIVI_MACHINE_LEARNING.md` retrace ses 18 parties et les décisions remplacées. `GUIDE_INFERENCE.md` ne décrit que les candidats d’Aimad. `results/` sépare sélection et essais, `models/` conserve les estimateurs ajustés, `figures/` les diagnostics. Pas de notebook 11 de comparaison commune, de service backend, d’interface frontend, de suite de tests applicatifs ou d’artefact promu en production.

**Environnement.** Python, Jupyter/IPython, NumPy et Pandas pour les données, Matplotlib et Seaborn pour l’exploration, SciPy pour les matrices creuses et Spearman, Scikit-learn pour les transformations, modèles et mesures, XGBoost pour les arbres boostés, Joblib pour la persistance. Git pour les versions. `requirements.txt` ne fixe pas les versions et omet XGBoost. `requirements_inference.txt` fixe NumPy 2.5.5, Pandas 3.1.2, SciPy 1.18.1, Scikit-learn 1.10.0, Joblib 1.6.0, XGBoost 3.5.0 et ipykernel 7.4.0. Il ne couvre pas seul tous les notebooks graphiques. La démo enregistrée utilise Python 3.14.4. L’environnement local d’audit utilise Python 3.12.16, les cinq premières bibliothèques aux versions indiquées et ne contient pas XGBoost.

## 2. Données et exploration

Source déclarée dans le README et le suivi, [Ironman 140.6 Results Dataset 2002–2024 sur Kaggle](https://www.kaggle.com/datasets/miguswong/ironman-140-6-results-dataset-2002-2024). Le fichier local pèse 237 902 717 octets. SHA-256 contrôlé `ec01e85f5de206e9e9fc00c583e7e51b00656bb96a40f28a7998143a08efd78f`. Provenance exacte du fichier brut ayant servi aux modèles fusionnés — Non disponible.

Une ligne représente une inscription, éventuellement sans départ. Les cellules 16, 18–21, 30–36 et 52 de 01 donnent **1 096 719 lignes, 19 colonnes, 587 identifiants de course et 529 970 identifiants d’athlètes renseignés distincts**. Le maximum observé pour un même identifiant est de 173 lignes. Les noms, liens et identifiants individuels ne sont pas reproduits.

| Champ | Signification et usage | Absences brutes |
|---|---|---:|
| `bib` | Dossard dans la course | 0 |
| `Name` | Nom, exclu | 206 |
| `athleteLink` | Lien personnel, exclu | 76 217 |
| `Country` | Pays déclaré, entrée | 2 |
| `Gender` | Genre déclaré, entrée | 266 |
| `Division` | Division d’inscription, entrée | 40 |
| `divLink` | Lien de division, exclu | 27 380 |
| `divisionRank` | Place dans la division | 201 023 |
| `overallTime` | Temps final, cible | 205 807 |
| `overallRank` | Place générale, cible | 198 946 |
| `swimTime` | Durée de natation | 149 149 |
| `swimRank` | Place de natation | 150 011 |
| `bikeTime` | Durée du vélo | 160 922 |
| `bikeRank` | Place du vélo | 161 745 |
| `runTime` | Durée de course à pied | 207 008 |
| `runRank` | Place de course à pied | 207 807 |
| `finishStatus` | Statut final, cible | 0 |
| `raceID` | Identifiant de compétition | 0 |
| `athleteID` | Identifiant d’athlète | 76 217 |

**Qualité.** 01, cellules 61–69, 89–107 et 259–264. Douze copies exactes DNS en excès. Après leur retrait, 40 répétitions supplémentaires de couples course/dossard et 1 188 de couples course/athlète renseigné subsistent. Ce ne sont pas des preuves suffisantes de doublons. Sur 945 488 inscriptions contrôlées dans les divisions comparables, 1 933 désaccords genre/division sont conservés. Parmi 892 707 finishers, 2 553 n’ont pas de temps total et 2 140 pas de rang. Ces groupes peuvent se recouper. L’absence d’un chrono peut révéler un abandon, d’où l’exclusion de ces champs et de leurs indicateurs d’absence des prédicteurs avant départ.

**Univariée.** 01, cellules 93–99, 110–145. Les 890 912 temps totaux renseignés ont une moyenne de 12,6504 h, une médiane de 12,5417 h, un écart-type de 1,8592 h, des quartiles de 11,2583 et 13,9708 h et des extrêmes de 6,1494 et 23,55 h. Médianes de natation, vélo et course à pied de 76,18 min, 6,23 h et 4,74 h. La natation est asymétrique à droite et atteint 1 375,4 min, à investiguer. Male représente 81,08 % des lignes et Female 18,90 %. Les inscriptions ne décrivent pas des individus uniques.

Les bornes IQR du total [25 882,5 à 64 942,5] secondes signalent 83 valeurs, dont 58 également repérées par le Z-score. L’IQR signale 32 697 durées de natation, 4 824 de vélo et 4 730 de course à pied. Sur 864 283 lignes avec quatre durées positives, 1 809 totaux sont inférieurs à la somme des disciplines. Vérifier parcours et conventions de chronométrage avant exclusion. Un dépassement statistique ne suffit pas à invalider une performance.

**Bivariée et multivariée.** 01, cellules 149–152, 164–188, 203–225. Chez les finishers, les corrélations utilisent les paires disponibles. La matrice et les nuages de points complètent les comparaisons par groupe. Le graphique échantillonné en cellule 203 utilise 3 000 lignes.

| Paire | Pearson | Spearman |
|---|---:|---:|
| Natation / total | 0,5771 | 0,6100 |
| Vélo / total | 0,8865 | 0,8933 |
| Course à pied / total | 0,8337 | 0,8942 |
| Vélo / course à pied | 0,6119 | 0,6630 |
| Total / rang | 0,7454 | 0,7697 |
| Rang vélo / rang général | 0,9277 | 0,9268 |
| Rang à pied / rang général | 0,9304 | 0,9302 |

Le total inclut les segments. Leur forte corrélation n’autorise pas à les utiliser avant le départ. Sur 889 958 participations comparées, les médianes de temps sont de 12,364 h pour Male et 13,346 h pour Female. Les écarts varient de 55 à 69 minutes entre les six tranches étudiées. De 25–29 à 50–54 ans, la proportion de finishers parmi les inscrits passe de 85,16 à 75,82 % pour Female et de 86,11 à 79,50 % pour Male. Les dix libellés pays examinés présentent des médianes entre 11,430 et 13,252 h. Ces écarts mêlent profils, compétitions et volumes différents. Ils ne démontrent pas de causalité et les proportions sur tous les inscrits ne sont pas les taux du scénario binaire.

## 3. De la source aux matrices

### 3.1. Chaîne d’Othmane

1. **Structure.** 01, cellules 231–274. Copie du brut, suppression des douze doublons exacts, conservation des index. Sur 99 736 durées courtes de natation reconnues en minutes et secondes, ajout du préfixe d’heure zéro. Conversion des quatre chronos avec `pd.to_timedelta(errors="coerce").dt.total_seconds()`. Aucun échec supplémentaire, zéro ou durée négative dans le bilan 246. Espaces externes supprimés et casse harmonisée selon les dictionnaires de la cellule 252. Le pays passe de 681 à 646 modalités et la division de 95 à 94. Restent 1 096 707 inscriptions, dont 892 707 Finisher, 105 522 DNF, 95 191 DNS, 3 169 DQ et 118 NC.
2. **Séparation commune.** 01, cellules 276–295. Tirage aléatoire par inscription, `test_size=0.2` et `random_state=42` sans stratification. Train 877 365, Test 219 342. Les index sont disjoints mais 90 846 identifiants d’athlètes renseignés et les 587 compétitions sont communs. Cela mesure une généralisation à des inscriptions, pas nécessairement à des athlètes ou courses inédits.
3. **Filtres indépendants sur chaque ensemble.** 01, cellules 298–334. Temps et rang exigent Finisher et la cible correspondante renseignée et positive. Classification limitée à Finisher et DNF. DNS, DQ et NC exclus. Le ZIP conserve la même ligne dans plusieurs problèmes si elle satisfait leurs critères. Six CSV intermédiaires de 19 colonnes avec index d’origine.
4. **Entrées.** 02–04, cellules 13–17. Country, Gender, Division. Aucun temps, rang, statut, nom, lien, dossard ou identifiant en entrée. Le pays absent prend le mode du Train spécifique, United States. Gender et Division absents deviennent Non renseigné. Désaccords conservés. Aucun pays rare fusionné arbitrairement.
5. **Référence B.** OneHotEncoder avec `handle_unknown="ignore"`, ajusté sur le Train. Les catégories inconnues au Test laissent à zéro le bloc concerné. Code de calcul du mode et de l’encodage en 02 cellules 27–31 et 65–67, 03 cellules 50–54 et 62–64, 04 cellules 43–47 et 68–70. L’ordre des blocs est Country, Gender, Division, dans l’ordre interne de l’encodeur. Aucune mise à l’échelle des indicateurs.
6. **Version E.** Extraction avant imputation sur la division originale (02 et 03 cellule 92, 04 cellule 98). Les tranches fermées M/F donnent deux bornes et leur milieu. Les mesures d’âge ont des corrélations supérieures à 0,999. Les bornes et Age_group restent descriptives. Médiane et StandardScaler calculés uniquement sur le Train spécifique (02/03 cellules 123 et 132, 04 cellules 129 et 138). La valeur de remplacement est 42 dans chaque Train. Le milieu n’est pas l’âge réel.

| Ordre des cinq colonnes après B | Sens |
|---|---|
| 1. Age_mid_standardise | Milieu imputé puis centré et réduit, seul ajout standardisé |
| 2. Is_professional | MPRO ou FPRO |
| 3. Is_relay | RELAY, MRELAY ou FRELAY |
| 4. Age_absent | Tranche complète absente, y compris professionnels et relais |
| 5. Division_incertaine | Ni tranche lisible ni code pro ou relais reconnu. Distingue les deux zéros de remplacement de deux absences d’appartenance confirmées. |

Les nouvelles colonnes sont déterministes à partir de Division avant imputation et standardisation. Aucun historique sportif, moyenne de cible ou identifiant continu. Les 02–04 exportent en cellules 167–169, 168–170 et 174–176. Chaque chemin `data/processed/{objectif}/{version}/` utilise X_train.npz et X_test.npz creux, y_train.csv et y_test.csv avec colonne index et cible, feature_names.csv avec colonne feature et preprocessing.joblib avec dictionnaire de règles, ordre et objets ajustés. L’index sert à tracer les lignes. La ligne i de X correspond à la position i dans y.

### 3.2. Deux familles incompatibles dans le même répertoire

**Famille A, livraison locale** — les dimensions des cellules 300–320 de 01 et des sections 17 des trois notebooks sont confirmées dans les NPZ et y locaux. B et E ont les mêmes lignes, le même y et le même bloc initial.

| Objectif / cible | Train × B ou E | Test × B ou E | Absences pays, genre, division Train / Test | Âge absent Train / Test | Division incertaine Train / Test | Lignes Test avec modalité inconnue |
|---|---|---|---|---:|---:|---:|
| regression / overallTime en s | 711 846 × 603 ou 608 | 178 308 × 603 ou 608 | 2, 156, 21 / 0, 40, 9 | 15 045 / 3 774 | 3 986 / 970 | 54 |
| classification / finishStatus | 798 462 × 656 ou 661 | 199 767 × 656 ou 661 | 2, 192, 25 / 0, 49, 11 | 19 536 / 4 854 | 5 005 / 1 237 | 64 |
| ranking / overallRank | 712 182 × 603 ou 608 | 178 385 × 603 ou 608 | 2, 156, 21 / 0, 40, 9 | 15 062 / 3 778 | 3 988 / 971 | 55 |

Temps Train de 22 138 à 84 600 s, Test de 22 672 à 84 780 s. Rangs entiers de 1 à 2 766 et de 1 à 2 763. L’IQR et le Z-score du Train signalent 62 et 42 temps, 168 et 191 rangs, sans suppression (02 c.43/49 et 04 c.56/62). Classe 1 = Finisher, 0 = DNF (03 c.27–29). Le Train contient 713 894 arrivées et 84 568 abandons, le Test 178 813 et 20 954. Ni SMOTE ni rééchantillonnage. Le Test est conservé dans ses proportions d’origine.

**Famille M, modèles fusionnés** — sorties de la cellule 10 de 05, 07 et 09, tailles apprises des scalers E et métadonnées des estimateurs. Les colonnes ci-dessous sont celles des fichiers suivis par Git.

| Objectif | Train M | Écart de lignes M − A | B → E attendues | Blocs pays + genre + division | Fit / Val M | Test M |
|---|---:|---:|---:|---:|---:|---|
| Temps | 681 672 | −30 174 | 584 → 589 | 508 + 3 + 73 | 545 337 / 136 335 | Non disponible |
| Statut | 762 440 | −36 022 | 627 → 632 | 542 + 3 + 82 | 609 952 / 152 488 | Non disponible |
| Rang | 681 997 | −30 185 | 585 → 590 | 508 + 3 + 74 | 545 597 / 136 400 | Non disponible |

**Preuve de la divergence.** Les 40 entrées du ZIP passent le contrôle CRC. Comparaison SHA-256 avec les chemins locaux, exactement 12 fichiers diffèrent, les six feature_names.csv et les six preprocessing.joblib. Les douze NPZ et les douze y sont identiques au ZIP. Les objets suivis par Git ont été ajoutés par `59bea91` sous les mêmes chemins que les fichiers de livraison ignorés. Le ZIP local n’est pas suivi. Ne pas l’extraire sur les schémas des modèles.

| B du ZIP contre B de Git | Noms propres au ZIP | Noms propres à Git | Positions différentes sur la largeur commune |
| --- | --- | --- | --- |
| Temps | 45 | 26 | 576 / 584 |
| Statut | 57 | 28 | 613 / 627 |
| Rang | 45 | 27 | 577 / 585 |

Une simple suppression des dernières colonnes ou un remplissage de zéros ne corrigerait ni le vocabulaire ni l’ordre. La cause de la différence des cohortes n’est pas établie. Les conclusions de 06, 08 et 10 signalent déjà des effectifs différents du guide. Ne pas supposer que les lignes manquantes sont une période, un pays ou un filtre précis.

**Contrôle de bout en bout.** En lecture seule, les six préparations contenues dans le ZIP ont reproduit les 12 NPZ A à partir des CSV intermédiaires par blocs de 35 000 lignes, avec zéro différence de valeur. Index, cibles et listes de colonnes du ZIP concordent. Les matrices locales sont finies, les index uniques et disjoints, les cibles complètes. Cette vérification valide la préparation A, sans établir le lignage des modèles M. Les fichiers X/y de M et leurs identifiants de version restent à retrouver.

## 4. Protocole réel de modélisation

Les six notebooks chargent uniquement `X_train.npz`, `y_train.csv` et `feature_names.csv` des deux versions. Ils ne lisent pas les matrices Test pour entraîner ou classer les candidats. Le code ne sélectionne pas de sous-ensemble de colonnes, il utilise toutes les colonnes M, avec les réserves de traçabilité exposées plus haut.

- **Aimad** (05, 07, 09, c.6–14) convertit le CSR en float32. Vérification des deux y avec leurs index, du nombre de colonnes, des valeurs finies et de l’égalité du bloc B dans E. La cellule 12 sépare les positions avec la graine 42, 20 % de validation, stratification uniquement sur le statut. La cellule 14 définit les candidats et les mesures. Les cellules 16–22 testent la configuration initiale, 24 la seconde, 26–28 produisent les diagnostics, 30 sauvegarde et 32 compare les versions.
- **Amine** (06, 08, 10, c.5–13 ou 14) conserve le CSR lu sans conversion explicite vers float32. Il vérifie tailles, index et cibles avant un tirage interne de même principe en c.12 de 06 et c.11 de 08/10. `ParameterGrid` énumère des réglages évalués sur un seul lot de validation, sans validation croisée. Les modèles sélectionnés sont sauvegardés directement en 06 c.30 et 08/10 c.29.
- Les positions internes sont partagées entre B et E dans chaque notebook. La méthode initiale autorise une validation tirée du Train pour régler les paramètres (GUIDE_MODELISATION.md, fin du document). Cette seconde séparation réduit le volume réellement utilisé pour ajuster les modèles. Elle ne remplace pas le Test final et ne constitue pas une Cross Validation. Aucun réajustement final sur 100 % du Train n’est documenté.
- **Preuve et limite.** Les forêts sérialisées indiquent respectivement 545 337 et 609 952 exemples d’ajustement. Les sorties d’Aimad donnent les trois tailles M. Les CSV d’Amine et les PNG de classification sont compatibles avec ce protocole. Pour ses régressions, la taille exacte des lignes d’apprentissage n’est pas enregistrée directement dans les sorties. Le partage commun entre auteurs est plausible, mais non démontré ligne à ligne.

### Empreintes de validation

Préfixes SHA-256 sur les index d’origine des lignes de Val, int64 petit-boutiste dans l’ordre du tirage. À gauche, sortie c.12 d’Aimad. À droite, contrôle de l’audit en reproduisant seulement les positions sur le Train A, sans entraînement ni réécriture.

| Objectif | M enregistré | A recalculé |
|---|---|---|
| Temps | 5e84c378b435a61e | 9b833231cecb214d |
| Statut | 93dfb484efbbb27a | 7b56ed71c51a1571 |
| Rang | 80bd39d92df21dc8 | 819e0b52d782786b |

Les valeurs ne coïncident pas. De plus, 06 c.12 hache les positions `idx_val` et tronque à 16 caractères, alors que 05 hache `y_val.index`. Même avec des données identiques, ces contrôles portent sur deux objets différents. Les cellules de séparation d’Amine n’ont aucune sortie sauvegardée. Une graine partagée ne garantit pas les mêmes observations si le contenu ou l’ordre varie.

### Sources des résultats

Chaque algorithme sous `results/{objectif}/` a un fichier `{nom}_results.csv` avec les deux configurations retenues et un fichier `{nom}_tuning.csv` avec le détail des essais. Le préfixe reprend le nom du modèle sans son suffixe de version. Les 48 lignes de réglage ont été lues. Les 12 scores principaux des fichiers results correspondent aux minima MAE ou maxima F1 DNF des fichiers tuning. Les champs vides ou NaN réservés aux autres tâches ne représentent pas des scores nuls.

Les colonnes Fit ci-dessous proviennent des fichiers de réglage. Les autres métriques sont des résultats de **validation interne**, sauf indication contraire. Temps en secondes pour le fit retenu et la prédiction du lot Val, hors chargement, préparation et recherche complète. Le chronométrage n’est pas homogène entre machines et certaines mesures incluent aussi predict_proba. Coût de prédiction d’une requête utilisateur — Non disponible. Tout indicateur Fit absent des tableaux et toutes les métriques Test des 12 candidats — **Non disponible**.

## 5. Régression du temps final

`overallTime` reste en secondes. Les deux méthodes minimisent la MAE de validation pour sélectionner les réglages. MSE non publiée séparément, calculée ici comme RMSE² à partir des CSV non arrondis. L’unité est la seconde carrée. Les autres erreurs temporelles sont également présentées en minutes.

| Modèle | Fit MAE min | Val MAE s | MAE min | MSE dérivée s² | RMSE s | RMSE min | R² | Fit s | Préd. s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 05 RF temps B | 79,492596 | 4 792,104 | 79,86840 | 34 507 443,1 | 5 874,304 | 97,905 | 0,238148 | 24,096 | 0,3300 |
| 05 RF temps E | 79,105957 | 4 769,194 | 79,48656 | 34 278 819,5 | 5 854,812 | 97,580 | 0,243195 | 28,778 | 0,3199 |
| 06 XGB temps B | 78,109179 | 4 714,145 | 78,56909 | 33 643 498,0 | 5 800,302 | 96,672 | 0,257222 | 76,911 | 1,3995 |
| 06 XGB temps E | 78,112830 | 4 713,333 | 78,55556 | 33 627 012,4 | 5 798,880 | 96,648 | 0,257586 | 92,201 | 1,2971 |

**05 · RandomForestRegressor** — `results/regression/random_forest_{results,tuning}.csv`. Moyenne de 60 arbres avec bootstrap, erreur quadratique, profondeur 12 puis 20, feuille minimale 15, min_samples_split 2, max_features 0,25, 4 tâches, graine 42. Profondeur 20 retenue en B et E. La MAE initiale passe de 81,391 à 79,868 min en B et de 80,739 à 79,487 en E. Sur les configurations retenues, l’écart Val − Fit est d’environ 0,38 min. Le graphique oppose prédictions et valeurs réelles puis affiche les importances et les résidus.

**06 · XGBRegressor** — `results/regression/xgboost_{results,tuning}.csv`. Boosting d’arbres pour cible numérique, histogrammes, réglage sur la MAE, plafond 2 000 arbres, arrêt après 50 tours sans amélioration, fractions de lignes et de colonnes 1, graine 42, n_jobs −1. Référence 0,1 / profondeur 6 / poids enfant minimal 1. C.24, grille de 12 combinaisons par version, taux 0,05 ou 0,1, profondeur 4, 6 ou 8, min_child_weight 1 ou 10. Choix B 0,1 / 6 / 10 et E 0,1 / 4 / 10. Écarts Val − Fit de 0,460 et 0,443 min. Le même lot guide l’arrêt anticipé et le choix du réglage.

**Point de reproduction.** En c.30 le CSV retire early_stopping_rounds et remplace n_estimators par best_iteration + 1. Les métadonnées des deux fichiers indiquent best_iteration 1 787 et 1 649, soit 1 788 et 1 650 tours utiles, mais 1 838 et 1 700 arbres stockés. Conserver le comportement de prédiction de l’estimateur sélectionné et vérifier la plage d’arbres si conversion vers un autre moteur. Une prédiction avec tous les arbres pourrait différer.

**Lecture.** XGBoost E affiche la plus petite MAE, 78,556 min, environ 1 h 19, et le meilleur R² de ce groupe, 0,2576. Son avantage sur la forêt E est d’environ 56 secondes. La médiane de Fit donne une MAE de 92,50 min selon le texte de 06 c.17–18 et 31. La cellule de calcul n’a pas de sortie sauvegardée. Gain indicatif de 13,94 min, soit environ 15,1 %, par rapport à ce repère. Ne pas confondre cette médiane avec la version baseline, qui utilise bien un modèle. Les erreurs restent importantes pour fixer un objectif horaire individuel.

## 6. Classification Finisher / DNF

`finishStatus` est déjà encodé. Les deux modèles choisissent la classe maximale de `predict` sans seuil personnalisé documenté. Pour les alertes, les codes utilisent explicitement `pos_label=0` et la colonne de `predict_proba` correspondant à 0 dans `classes_`. La ROC-AUC oppose l’indicateur y = 0 au score DNF. L’accuracy décrit les deux classes, la balanced accuracy est la moyenne de leurs rappels.

| Modèle | Fit F1 DNF | Accuracy | Préc. DNF | Rappel DNF | F1 DNF | Bal. acc. | AUC DNF | Fit s | Préd. s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 07 Logistique B | 0,222744 | 0,659108 | 0,146762 | 0,477935 | 0,224566 | 0,578955 | 0,615990 | 2,549 | 0,0038 |
| 07 Logistique E | 0,222748 | 0,657783 | 0,146544 | 0,479586 | 0,224491 | 0,578946 | 0,615927 | 4,052 | 0,0034 |
| 08 RF statut B | 0,220383 | 0,557860 | 0,134072 | 0,601054 | 0,219240 | 0,576970 | 0,614201 | 87,375 | 1,5134 |
| 08 RF statut E | 0,221704 | 0,589804 | 0,136520 | 0,558067 | 0,219374 | 0,575763 | 0,614120 | 158,617 | 1,0000 |

**07 · LogisticRegression** — `results/classification/logistic_regression_{results,tuning}.csv`. Solveur lbfgs, 500 itérations maximum, intercept, tolérance 0,0001, alpha 1, l1_ratio 0 selon le CSV Scikit-learn 1.10, graine 42. Les chaînes « deprecated » du JSON représentent des paramètres d’API dépréciés, pas des réglages à transférer aveuglément. Pondération absente puis balanced. Le F1 DNF de Val passe de 0,00152 à 0,22457 en B et de 0,00957 à 0,22449 en E. La pondération est retenue dans les deux cas.

**08 · RandomForestClassifier** — `results/classification/random_forest_{results,tuning}.csv`. 100 arbres, max_features sqrt, n_jobs −1, graine 42, profondeur non bornée par le code. Grille des poids None ou balanced et des feuilles de taille minimale 1 ou 5. Sélection balanced et 5 pour les deux versions. La référence B non pondérée avec feuille 1 donne 89,65 % d’accuracy, 0,51 % de rappel DNF et un F1 DNF de 0,01016. La pondération a beaucoup plus d’effet sur le rappel que les cinq colonnes supplémentaires. Aucune synthèse de données, suppression d’exemples ou modification de la distribution de Val ou Test observée.

### Matrices de confusion et lecture par classe

Effectifs de Val M, 15 749 DNF et 136 739 finishers. Lignes réelles, colonnes prédites, ordre DNF puis Finisher (F). Les quatre cases de chaque matrice sont écrites sur une ligne. Contrôle par lecture des diagnostics PNG et reconstruction à partir de la précision, du rappel et de l’effectif, avec vérification de l’accuracy. Les trois mesures Finisher sont **dérivées** des effectifs.

| Modèle | DNF → DNF | DNF → F | F → DNF | F → F | Préc. F | Rappel F | F1 F |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 07 Logistique B | 7527 | 8222 | 43760 | 92979 | 0,9188 | 0,6800 | 0,7815 |
| 07 Logistique E | 7553 | 8196 | 43988 | 92751 | 0,9188 | 0,6783 | 0,7804 |
| 08 RF statut B | 9466 | 6283 | 61138 | 75601 | 0,9233 | 0,5529 | 0,6916 |
| 08 RF statut E | 8789 | 6960 | 55590 | 81149 | 0,9210 | 0,5935 | 0,7218 |

**Référence majoritaire déduite.** Toujours prédire Finisher donne 136 739 / 152 488, soit 89,67 % d’accuracy, 50 % de balanced accuracy, rappel et F1 DNF nuls. La précision DNF est indéfinie sans alerte, ramenée à zéro selon la convention du code. Le rappel Finisher est de 100 %. Cette proportion diffère du repère de 89,41 % du Train A. Même annoncer systématiquement DNF donnerait un F1 DNF d’environ 0,187 sans pouvoir de discrimination.

**Choix conditionnel.** La logistique B domine en F1 DNF, AUC et très légèrement en balanced accuracy. Elle détecte 7 527 abandons et en manque 8 222. Sur 51 287 alertes, 43 760 sont fausses. La forêt B repère 1 939 abandons de plus, mais déclenche 17 378 fausses alertes supplémentaires. Son rappel de 60,11 % peut être préféré si manquer un abandon est particulièrement coûteux. Aucun seuil métier ou budget d’alertes n’est fourni. Les AUC proches de 0,615 et les précisions de 13 à 15 % indiquent une discrimination limitée. Les scores pondérés ne sont pas des probabilités de risque calibrées. Average Precision enregistrée — Non disponible, même si les courbes précision-rappel existent.

Les écarts Fit/Val des modèles pondérés retenus ne dépassent pas 0,003 en F1. La forêt non pondérée à feuille 1 présente en revanche un F1 Fit proche de 0,0206 contre environ 0,010 en Val. Les deux niveaux sont très bas. La difficulté principale reste la détection de la minorité.

## 7. Classement général

L’unité est la place, avec 1 pour le meilleur. Les deux algorithmes estiment `overallRank` comme valeur numérique chez les finishers classés. Ils n’utilisent ni groupe de course, ni objectif pairwise ou listwise, ni optimisation d’un ordre par course. **Il s’agit de régression du rang brut, pas de Learning to Rank.**

| Modèle | Fit MAE | Val MAE | RMSE | R² | Spearman | Fit s | Préd. s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 09 XGB rang B | 450,541748 | 452,004120 | 548,377322 | 0,144733 | 0,364767 | 3,101 | 0,1557 |
| 09 XGB rang E | 449,645752 | 451,198547 | 547,748802 | 0,146692 | 0,366963 | 3,599 | 0,2001 |
| 10 Linéaire B | 450,668614 | 452,190174 | 548,296287 | 0,144986 | 0,366745 | 4,450 | 0,0017 |
| 10 Linéaire E | 450,668171 | 452,190445 | 548,295868 | 0,144987 | 0,366734 | 5,358 | 0,0025 |

**09 · XGBRegressor** — `results/ranking/xgboost_{results,tuning}.csv`. Objectif reg:squarederror, 150 arbres, taux 0,08, méthode hist, profondeurs 4 et 7, n_jobs 4, graine 42. Profondeur 7 retenue sur les deux versions. En profondeur 4, MAE de 454,389 et 452,522 places. Pas d’arrêt anticipé indiqué. La corrélation de Spearman est calculée globalement sur Val.

**10 · LinearRegression** — `results/ranking/linear_regression_{results,tuning}.csv`. Moindres carrés, n_jobs −1, avec puis sans intercept, sans régularisation. Le tirage utilise 42, l’estimateur n’a pas de random_state. Sans intercept dans les deux fichiers retenus. Avec intercept, MAE B 452,190717 et E 452,190838. La différence est inférieure à 0,001 place. Les blocs d’indicatrices et leurs dérivés sont redondants, donc les coefficients individuels sont difficiles à interpréter.

**Lecture.** XGBoost E atteint 451,199 places de MAE, 547,749 de RMSE et environ 0,367 de Spearman. Il devance la meilleure variante linéaire en MAE d’environ une place. Les écarts Fit/Val sont voisins de 1,5 place. La valeur associée à une 100ᵉ place dépend de la taille et du niveau du peloton. La corrélation globale peut masquer des inversions au sein d’une course. Aucune garantie de rang unique, entier, positif ou inférieur au nombre de classés. Un modèle naïf de rang mesuré sur la même validation est **Non disponible**. La médiane Train de la famille A ne fournit pas ce score.

## 8. Apport des cinq colonnes et conditions de comparaison

Les différences sont **E moins B** à partir des valeurs non arrondies des CSV. Une baisse d’erreur est favorable, une hausse de F1, R², AUC ou Spearman est favorable. Les différences de proportions sont en unités de score.

| Temps | Δ MAE s | Δ MAE min | Δ RMSE s | Δ R² |
| --- | --- | --- | --- | --- |
| RF temps | -22,9104605 | -0,3818410 | -19,4919796 | +0,0050475 |
| XGB temps | -0,8120091 | -0,0135335 | -1,4212765 | +0,0003640 |

| Statut | Δ accuracy | Δ précision DNF | Δ rappel DNF | Δ F1 DNF | Δ balanced accuracy | Δ AUC DNF |
| --- | --- | --- | --- | --- | --- | --- |
| Logistique | -0,0013247 | -0,0002188 | +0,0016509 | -0,0000749 | -0,0000083 | -0,0000628 |
| RF statut | +0,0319435 | +0,0024479 | -0,0429869 | +0,0001344 | -0,0012066 | -0,0000802 |

| Rang | Δ MAE | Δ RMSE | Δ R² | Δ Spearman |
| --- | --- | --- | --- | --- |
| XGB rang | -0,8055725 | -0,6285203 | +0,0019594 | +0,0021956 |
| Linéaire | +0,0002710 | -0,0004196 | +0,0000013 | -0,0000106 |

- **Temps.** La forêt gagne 22,91 secondes avec les mêmes réglages, soit moins de 0,5 % de sa MAE. XGBoost gagne 0,812 seconde avec profondeur et nombre de tours différents. Dans le CSV de réglage, à taux 0,1, profondeur 6 et poids minimal 10, la MAE passe de 4 714,145 à 4 713,501 secondes. Les tours optimaux diffèrent encore. L’effet isolé des variables est donc incertain.
- **Statut.** E diminue légèrement le F1 de la logistique. Pour la forêt, la précision et l’accuracy montent mais le rappel recule d’environ 4,30 points. La balanced accuracy et l’AUC baissent. Une meilleure accuracy ne suffit pas à retenir E.
- **Rang.** XGBoost gagne environ 0,81 place sur une erreur supérieure à 450. La régression linéaire perd environ 0,00027 place en MAE malgré une très légère baisse de RMSE. L’ordre des deux versions dépend du critère.
- **Portée.** Même index et même graine par version dans le code, même protocole visé entre auteurs, mais preuves d’identité incomplètes. Les essais ne fournissent ni incertitude ni preuve de supériorité sur le Test. Les ajouts facilitent certains découpages d’arbres et regroupements de modalités. Ils n’ajoutent aucune mesure indépendante de forme physique.

### Registre des 48 essais

Mesures Fit et Val en minutes pour 05/06, F1 DNF pour 07/08 et MAE en places pour 09/10. Réglage = profondeur pour 05/09, taux/profondeur/min_child_weight/tours retenus pour 06, pondération pour 07, pondération/feuille pour 08, intercept pour 10. None désigne l’absence de pondération. Les lignes décrivent les essais des CSV, pas nécessairement chaque appel à fit. En 06, les références initiales sont aussi présentes dans la grille.

| Source | Réglage | Fit | Val | Temps fit (s) |
| --- | --- | --- | --- | --- |
| 05 B | 12 | 81,013679 | 81,390614 | 19,002 |
| 05 E | 12 | 80,358721 | 80,738520 | 21,329 |
| 05 B | 20 | 79,492596 | 79,868404 | 24,096 |
| 05 E | 20 | 79,105957 | 79,486563 | 28,778 |
| 06 B | 0.05/4/1/2000 | 78,192832 | 78,640217 | 850,801 |
| 06 B | 0.05/4/10/2000 | 78,223159 | 78,628378 | 122,529 |
| 06 B | 0.05/6/1/2000 | 78,069550 | 78,595972 | 150,387 |
| 06 B | 0.05/6/10/1994 | 78,139208 | 78,582343 | 183,954 |
| 06 B | 0.05/8/1/2000 | 78,000245 | 78,585032 | 191,804 |
| 06 B | 0.05/8/10/1980 | 78,108646 | 78,571268 | 109,199 |
| 06 B | 0.1/4/1/1699 | 78,094510 | 78,592095 | 76,393 |
| 06 B | 0.1/4/10/2000 | 78,138607 | 78,576070 | 105,564 |
| 06 B | 0.1/6/1/1448 | 78,009538 | 78,579423 | 109,410 |
| 06 B | 0.1/6/10/1788 | 78,109179 | 78,569089 | 76,911 |
| 06 B | 0.1/8/1/1055 | 77,985207 | 78,577844 | 64,214 |
| 06 B | 0.1/8/10/1053 | 78,105400 | 78,570224 | 72,339 |
| 06 E | 0.05/4/1/2000 | 78,150467 | 78,606408 | 64,951 |
| 06 E | 0.05/4/10/1999 | 78,177274 | 78,591696 | 73,936 |
| 06 E | 0.05/6/1/1995 | 78,041094 | 78,573643 | 139,116 |
| 06 E | 0.05/6/10/1984 | 78,100281 | 78,561749 | 72,717 |
| 06 E | 0.05/8/1/1855 | 77,985421 | 78,574321 | 114,938 |
| 06 E | 0.05/8/10/1625 | 78,081294 | 78,560454 | 112,543 |
| 06 E | 0.1/4/1/1431 | 78,090696 | 78,579384 | 79,930 |
| 06 E | 0.1/4/10/1650 | 78,112830 | 78,555556 | 92,201 |
| 06 E | 0.1/6/1/1082 | 78,022063 | 78,569316 | 73,173 |
| 06 E | 0.1/6/10/1236 | 78,082579 | 78,558356 | 92,971 |
| 06 E | 0.1/8/1/929 | 77,976968 | 78,571762 | 119,464 |
| 06 E | 0.1/8/10/859 | 78,077934 | 78,560381 | 123,078 |
| 07 B | None | 0,001205 | 0,001522 | 0,869 |
| 07 E | None | 0,007161 | 0,009571 | 1,406 |
| 07 B | balanced | 0,222744 | 0,224566 | 2,549 |
| 07 E | balanced | 0,222748 | 0,224491 | 4,052 |
| 08 B | None/1 | 0,020551 | 0,010155 | 324,717 |
| 08 B | None/5 | 0,000540 | 0,000381 | 103,404 |
| 08 B | balanced/1 | 0,224778 | 0,218218 | 178,121 |
| 08 B | balanced/5 | 0,220383 | 0,219240 | 87,375 |
| 08 E | None/1 | 0,020551 | 0,010279 | 266,360 |
| 08 E | None/5 | 0,001237 | 0,001522 | 116,711 |
| 08 E | balanced/1 | 0,224779 | 0,218240 | 406,043 |
| 08 E | balanced/5 | 0,221704 | 0,219374 | 158,617 |
| 09 B | 4 | 453,159119 | 454,389252 | 2,358 |
| 09 E | 4 | 451,278839 | 452,522034 | 2,315 |
| 09 B | 7 | 450,541748 | 452,004120 | 3,101 |
| 09 E | 7 | 449,645752 | 451,198547 | 3,599 |
| 10 B | True | 450,666896 | 452,190717 | 5,383 |
| 10 B | False | 450,668614 | 452,190174 | 4,450 |
| 10 E | True | 450,667907 | 452,190838 | 5,802 |
| 10 E | False | 450,668171 | 452,190445 | 5,358 |

### Fichiers graphiques

Chaque nom complet s’obtient en concaténant le préfixe et un suffixe. Les 39 fichiers PNG ont passé le contrôle de structure. Les sorties intégrées de 05/07/09 contiennent également les diagnostics et comparaisons en cellules 26 et 28.

| Source | Préfixe | Suffixes des PNG |
| --- | --- | --- |
| 05 | `figures/regression/random_forest_` | `baseline_diagnostic.png`, `baseline_residuals.png`, `comparison.png`, `enriched_diagnostic.png`, `enriched_residuals.png` |
| 06 | `figures/regression/xgboost_` | `baseline_enriched_metrics.png`, `baseline_importance.png`, `baseline_predictions.png`, `baseline_residuals.png`, `baseline_target.png`, `enriched_importance.png`, `enriched_predictions.png`, `enriched_residuals.png` |
| 07 | `figures/classification/logistic_regression_` | `baseline_courbes.png`, `baseline_diagnostic.png`, `comparison.png`, `enriched_courbes.png`, `enriched_diagnostic.png` |
| 08 | `figures/classification/random_forest_` | `baseline_confusion.png`, `baseline_enriched_metrics.png`, `baseline_importance.png`, `baseline_precision_recall.png`, `baseline_roc.png`, `enriched_confusion.png`, `enriched_importance.png`, `enriched_precision_recall.png`, `enriched_roc.png` |
| 09 | `figures/ranking/xgboost_` | `baseline_diagnostic.png`, `baseline_residuals.png`, `comparison.png`, `enriched_diagnostic.png`, `enriched_residuals.png` |
| 10 | `figures/ranking/linear_regression_` | `baseline_coefficients.png`, `baseline_enriched_metrics.png`, `baseline_predictions.png`, `baseline_residuals.png`, `enriched_coefficients.png`, `enriched_predictions.png`, `enriched_residuals.png` |

En 05/09, diagnostic = densité prédite/réelle et dix importances, residuals = histogramme des résidus. En 07, diagnostic = confusion et coefficients orientés DNF, courbes = ROC et précision-rappel. En 06, 08 et 10, voir respectivement cellules 10/26/28, 25/27 et 25/27. Les fichiers couvrent distribution de la cible temps, prédictions, résidus, importances ou coefficients et courbes de classification. Les comparaisons portent sur Val. Un coefficient ou une importance graphique ne mesure pas un effet causal.

## 9. Audit méthodologique et anomalies prioritaires

**Ce que le contrôle établit.** Dans A, pour chaque Train intermédiaire, le mode du pays, les ensembles de catégories après remplissage, la médiane du milieu et les moyenne et variance après imputation correspondent aux paramètres du ZIP. Le nombre de lignes vu par chaque scaler coïncide avec son Train. Cette concordance et les cellules fit_transform citées soutiennent un apprentissage sur Train seul pour les statistiques du preprocessing, après le nettoyage structurel. Les traitements du Test sont des transform. La préparation M ne peut pas être certifiée de la même façon sans ses données. Les trois scalers M indiquent qu’ils ont vu le Train M entier, validation interne comprise.

**Portée du contrôle de fuite.** Les variables temporelles et les résultats sportifs ne figurent pas dans les noms déclarés des entrées. Aucun entraînement sur le Test, choix explicite de paramètres via le Test, rééquilibrage du Test ou appel à une méthode de validation croisée n’apparaît dans 05–10. L’EDA commune précède le tirage, et 01 ainsi que les notebooks de préparation affichent des statistiques descriptives du Test. Le Test n’a donc pas été caché à toute exploration. Cela ne démontre pas que les prédictions finales ont été utilisées pour choisir les modèles. L’absence de données M empêche de prouver l’indépendance de son Test. La sélection des finishers définit une population conditionnelle et ne permet pas de conclure sur tous les partants.

| Gravité | Fichier ou emplacement | Preuve et conséquence | Correction proposée, non exécutée |
|---|---|---|---|
| Critique | `data/processed/`, ZIP, 05–10 c.9 ou 10 | Toutes les matrices A ont une largeur différente des schémas M. Les contrôles de dimension des six notebooks échoueraient avec cet assemblage. | Séparer physiquement les deux livraisons, obtenir une famille complète et versionnée, contrôler les sommes de fichiers avant tout lancement. |
| Critique | `models/`, `GUIDE_INFERENCE.md`, 06/08/10 conclusions | Les modèles ne sont pas reliés à une liste signée ou hachée des lignes de Fit, Val et Test. Le Test A pourrait inclure des inscriptions déjà vues en Fit M. | Retrouver la source, son ordre, les index et les matrices M. À défaut, décider collectivement d’un futur réentraînement cohérent sur une seule famille avant le bilan. Ne jamais évaluer M à l’aveugle sur A, même après réencodage. |
| Bloquant pour le bilan | `results/`, 05–10, absence du notebook 11 annoncé | Les fichiers de résultats n’ont pas de colonne de partition. Toutes les métriques de sélection proviennent de Val. Aucun résultat Test indépendant. | Étiqueter chaque partition, figer candidats et critères, vérifier l’indépendance puis évaluer une fois sur le Test correspondant. |
| Élevée | `requirements*.txt`, `models/classification/random_forest_*.joblib` | Les deux forêts de classe échouent au chargement. Versions Scikit-learn 1.8.0 et 1.10.0 mélangées. XGBoost absent du noyau local. | Valider des environnements isolés par famille d’artefacts, puis harmoniser les versions et contrôler les prédictions de référence. |
| Élevée | 02–04 c.63–69 et 132/138, 05–10 c.11–14 | Le prétraitement est appris avant la séparation interne. Les catégories, fréquences, médiane et échelle voient Val. C’est une contamination de validation, sans preuve de fuite de la cible. | Pour une future mesure stricte, réserver Val dans le Train brut puis ajuster sur Fit seulement. Reconstruire le bloc sur le Train entier après sélection. Aucun besoin de validation croisée. |
| Élevée | 05 c.12, 06 c.12, 07/09 c.12, 08/10 c.11 | Positions contre index originaux, empreintes absentes chez Amine. Pour des lignes réordonnées, la graine 42 ne suffit pas. | Publier un manifeste commun avec identifiants de lignes ordonnés, version de la source, hachages de X, y et liste ordonnée des colonnes. |
| Élevée pour une alerte | 07 c.14, 08 c.13, démo c.2 | Classes pondérées, précision DNF sous 15 %, score non calibré. Une probabilité affichée comme certitude serait trompeuse. | Définir le coût des erreurs, examiner calibration et seuil sur validation interne seulement, afficher un score avec limites. |
| Moyenne à élevée | 01 c.293–294, 05–10 | Les individus et événements peuvent être partagés. Une bonne erreur pour des inscriptions connues ne garantit pas le transfert à une autre saison. | Préciser le périmètre d’usage. Prévoir plus tard une épreuve séparée par temps, course ou athlète si c’est la généralisation visée. |
| Moyenne | 06 c.14, 24 et 30 | Arrêt anticipé et sélection sur le même Val. Nombre d’arbres stockés distinct des tours retenus, et réglages différents entre B et E. | Conserver le plafond, la patience, le meilleur tour, le nombre réel d’arbres et le lot de référence. Distinguer gain à réglage fixe et gain après optimisation. |
| Moyenne | 06, 08, 10 et résultats | Sorties vides, pas de manifeste de versions d’entraînement complet, Fit absent du CSV final. Le champ train change d’unité entre 05, 07 et 09. | Archiver un compte rendu exécuté et un schéma commun donnant partition, unité, version, paramètres, empreintes, durée et métriques. |
| Moyenne | `Demo_Aimad.ipynb` c.2, 6 et 8 | La démo vérifie la forme et l’ordre déclaré du prétraitement. La validation optionnelle vérifie la présence des fichiers, puis échoue sur leur forme locale. | Ajouter un contrôle d’identité des lots et un message explicite. Séparer la démo de profil de la validation locale. |
| Moyenne | `README.md`, `GUIDE_MODELISATION.md`, `SUIVI_MACHINE_LEARNING.md`, `.gitignore` | Le README décrit une livraison sans entraînement. Le suivi clôt uniquement la mission EDA. Les règles ignorent les exports mais douze fichiers sous processed sont déjà suivis. | Distinguer documentation de la livraison A, dépôt ML fusionné et démo M. Expliquer les éléments suivis et les chemins réservés à chaque livraison. |
| Moyenne | 09/10, démo c.2 | La régression peut retourner un rang impossible et l’arrondi seul ne suffit pas. | Signaler les sorties hors domaine, mesurer l’ordre par compétition et ne pas afficher de position officielle. |

La gravité qualifie le risque pour une comparaison ou une mise en service. Elle ne signifie pas que les scores ont été falsifiés. Le Test final n’a pas été utilisé pour départager les candidats pendant cet audit.

## 10. Performances et hypothèses d’amélioration

**Démontré.** Les modèles de temps font mieux que la médiane rapportée, mais gardent environ 79 minutes d’erreur moyenne. Le R² du meilleur candidat de rang est inférieur à 0,15. Les classifieurs pondérés récupèrent une partie des abandons en échange de nombreuses fausses alertes. Les faibles écarts Fit/Val sur les critères retenus ne montrent pas de surapprentissage massif. Ils n’excluent pas un biais lié au choix des réglages ou à la préparation commune. Les performances sur Fit lui-même sont modestes.

**Interprétation.** Des concurrents partageant les trois libellés ont les mêmes entrées. Un estimateur déterministe leur attribue la même prédiction même si leur niveau sportif diffère. L’ajout d’indicateurs issus de Division ne rompt pas cette égalité. Le faible gain d’algorithmes plus complexes est compatible avec une information insuffisante. Il ne permet pas d’attribuer toute l’erreur à un défaut d’algorithme, à la standardisation, ou à un sous-apprentissage démontré. Les limites de mesure, la diversité des épreuves et les populations filtrées comptent également.

**Pistes non évaluées.**

- Avant le départ, tester des informations connues à l’instant prévu, par exemple dénivelé officiel, parcours, distances modifiées annoncées, prévisions météo horodatées, expérience déclarée, chronos antérieurs ou volume d’entraînement si disponibles et autorisés. Aucun gain chiffré ne peut être promis.
- Pour un historique individuel, obtenir une date fiable de course et une clé stable. Les 19 colonnes n’offrent pas de date explicite et raceID ne prouve pas l’ordre temporel. Calculer chaque statistique à partir des seules courses terminées avant la prédiction, exclure l’épreuve courante et les courses futures, ne jamais faire circuler les résultats du Test dans les agrégats d’apprentissage. Prévoir une valeur de repli pour nouveaux athlètes ou identifiants absents et auditer les doublons.
- Pour une prédiction en course, fixer un point précis, par exemple la sortie de natation. Utiliser uniquement les segments et événements réellement disponibles à cet instant. Redéfinir la population à risque parmi ceux ayant atteint le point, exclure le futur et comparer au scénario avant départ sur une population comparable. Ce serait une autre tâche.
- Pour le rang, une position relative ou un ordre par course demanderait de définir un dénominateur et de réunir des groupes de course complets. Le nombre final de classés pourrait entrer dans la définition rétrospective d’une cible, pas comme information connue au départ. Pour une évaluation par course, privilégier des comparaisons au sein d’une même épreuve.

## 11. Inventaire et compatibilité des prédicteurs

Chaque fichier est un estimateur Joblib sans son prétraitement complet. Son chemin donne l’objectif et sa version. Les tailles proviennent du système de fichiers. Les entrées indiquent le nombre de colonnes numériques attendues, pas le nombre de champs du formulaire.

| Algorithme | Fichier | Octets | Entrées | Pile | Essai local |
| --- | --- | --- | --- | --- | --- |
| RF temps | `models/regression/random_forest_baseline.joblib` | 3 153 153 | 584 | S10 | OK |
| RF temps | `models/regression/random_forest_enriched.joblib` | 3 856 257 | 589 | S10 | OK |
| XGB temps | `models/regression/xgboost_baseline.joblib` | 3 238 100 | 584 | X | Statique |
| XGB temps | `models/regression/xgboost_enriched.joblib` | 2 297 797 | 589 | X | Statique |
| Logistique | `models/classification/logistic_regression_baseline.joblib` | 3 372 | 627 | S10 | OK |
| Logistique | `models/classification/logistic_regression_enriched.joblib` | 3 388 | 632 | S10 | OK |
| RF statut | `models/classification/random_forest_baseline.joblib` | 6 186 073 | 627 | S8 | Échec |
| RF statut | `models/classification/random_forest_enriched.joblib` | 6 888 473 | 632 | S8 | Échec |
| XGB rang | `models/ranking/xgboost_baseline.joblib` | 455 049 | 585 | X | Statique |
| XGB rang | `models/ranking/xgboost_enriched.joblib` | 576 543 | 590 | X | Statique |
| Linéaire | `models/ranking/linear_regression_baseline.joblib` | 5 125 | 585 | S8 | Avertissement |
| Linéaire | `models/ranking/linear_regression_enriched.joblib` | 5 165 | 590 | S8 | Avertissement |

**Ordre exact et interface.** Pour chaque ligne, prendre `data/processed/<objectif>/<version>/feature_names.csv` et `preprocessing.joblib` de la famille M du dépôt. Leurs listes ordonnées coïncident et le préfixe correspond à `encodeur.get_feature_names_out()`. L’ordre des trois blocs est celui de la section 3.2. Par exemple, temps B utilise les positions 1–508 pour Country, 509–511 pour Gender et 512–584 pour Division. En E, les positions 585–589 suivent l’ordre de la section 3.1. Statut B utilise 1–542, 543–545, 546–627 puis E ajoute 628–632. Rang B utilise 1–508, 509–511, 512–585 puis E ajoute 586–590. Une largeur seule ne démontre pas l’ordre vu lors du fit. Aucun nom d’athlète ni échantillon nominatif n’est requis pour utiliser les prédicteurs.

**Dépendances et tests effectués.** Les trois piles nécessitent le module de préparation, Pandas, NumPy, SciPy, Scikit-learn et Joblib. Tests sur quatre entrées synthétiques couvrant tranche, professionnel, relais, modalité inconnue et absence. Les nombres ne constituent pas des métriques de qualité.

- **S10** désigne les modèles Scikit-learn 1.10.0. Les deux forêts de temps et les deux logistiques ont accepté les CSR M en float32. La limite de parallélisme a été réduite en mémoire pour l’essai, sans toucher aux fichiers. Temps en secondes, classe entière 0 ou 1 et scores dans l’ordre des classes [0, 1]. Les deux exemples de durée du profil de démo sont cohérents avec les sorties de `Demo_Aimad.ipynb` c.4 après conversion en heures, minutes et secondes.
- **S8** désigne les estimateurs sérialisés sous Scikit-learn 1.8.0. Les deux forêts de classification lèvent `InconsistentVersionWarning` puis `__cinit__() takes exactly 4 positional arguments (3 given)` sous 1.10.0. Format attendu d’après 08, classe et probabilités, non vérifié en exécution. Les deux régressions linéaires prédisent malgré l’avertissement de version. Sur un profil synthétique de relais avec pays et genre inconnus, elles ont rendu environ −235 et −114 places. L’exécution ne certifie donc ni la portabilité ni la plausibilité.
- **X** désigne les quatre XGBRegressor. L’environnement local ne fournit pas XGBoost. Inspection statique des métadonnées sérialisées, version interne 3.5.0, largeurs num_feature conformes à M et 150 arbres pour chaque rang. Exécution locale — Non disponible. Le notebook de démo c.2–4 enregistre dans un autre environnement le chargement des six candidats d’Aimad et deux rangs arrondis, 840 et 888. Les deux XGBoost de temps d’Amine ne figurent pas dans cette démo. Leur sortie attendue est une durée numérique, celle des XGBoost de rang une place numérique avant arrondi.

Les vérifications donnent donc quatre prédicteurs fonctionnels sans avertissement observé sur les profils, deux chargements fonctionnels avec réserve majeure, deux échecs et quatre contrôles statiques. Aucune de ces observations ne valide l’utilisation des matrices A avec ces modèles.

## 12. Application TriPredict envisagée

### Contrat minimal proposé

1. Le frontend recueille `Country`, `Gender`, `Division` dans les libellés attendus. Signaler catégorie inconnue, champ absent ou désaccord genre/division. Ne pas inventer d’âge ni traiter un utilisateur comme professionnel uniquement sur la base d’un libellé approchant. Ne demander aucun résultat de la course dans le scénario avant départ.
2. Le backend choisit le couple objectif/version configuré. Charger côté serveur les artefacts de confiance, vérifier empreintes et dépendances, cible, version, noms ordonnés, largeur du modèle et vecteurs de référence. Refuser un assemblage incohérent. Les fichiers Joblib ne doivent pas être fournis librement par les utilisateurs.
3. Utiliser `notebooks/ironman_preparation.py`, fonction `transformer`, puis la représentation CSR du candidat. Conserver l’ordre et le type de l’entraînement. Ne jamais réajuster un encodeur sur une demande. Ne pas tronquer le vecteur pour obtenir artificiellement la largeur attendue.
4. Afficher une estimation de temps conditionnelle à l’arrivée, un score d’abandon identifié comme non calibré et, si plausible, une estimation de rang. Signaler un résultat hors domaine. Si le statut estimé est DNF, expliquer le caractère conditionnel des deux prédictions numériques. Ne pas transformer la MAE moyenne en intervalle individuel.
5. Prévoir gestion des erreurs, statut de disponibilité par modèle, version visible, tests sur catégories absentes et rares, confidentialité et suivi des distributions. L’interface peut présenter plusieurs scénarios ou une explication des entrées. Le choix du framework dépendra des contraintes de l’équipe, du serveur et de la charge.

**Fichiers requis par objectif et version.** Le modèle listé en section 11, le Joblib de préparation M correspondant, la liste des colonnes, le module Python et un environnement testé. Les matrices d’entraînement et les données nominatives ne sont pas nécessaires aux requêtes. Il manque un manifeste liant ces fichiers, des exemples de référence approuvés avec tolérances, une politique de seuil, des critères d’acceptation et un bilan indépendant. Aucun dossier d’application exécutable identifié.

**Prototype possible.** La forêt de temps E et la logistique B sont utilisables pour une démonstration technique locale limitée. XGBoost de rang E est illustré dans la démo existante, sous réserve de rétablir son environnement. Le meilleur score de durée vient d’un autre modèle que la démo d’Aimad. L’option de démonstration et le choix statistique provisoire répondent à deux questions différentes.

## 13. Synthèse finale

### 1. Tableau de tous les candidats sauvegardés

Mesure principale Fit et Val = MAE en minutes pour le temps, F1 DNF pour le statut et MAE en places pour le rang. La colonne complémentaire donne R² pour les régressions et ROC-AUC DNF pour les deux classifieurs. L’inférence est celle de l’environnement d’audit avec les schémas M.

| Source et modèle | Fit | Val | R² ou AUC | Inférence | Test |
| --- | --- | --- | --- | --- | --- |
| 05 RF temps B | 79,49260 | 79,868404 | 0,23815 | OK | Non disponible |
| 05 RF temps E | 79,10596 | 79,486563 | 0,24320 | OK | Non disponible |
| 06 XGB temps B | 78,10918 | 78,569089 | 0,25722 | Statique | Non disponible |
| 06 XGB temps E | 78,11283 | 78,555556 | 0,25759 | Statique | Non disponible |
| 07 Logistique B | 0,22274 | 0,224566 | 0,61599 | OK | Non disponible |
| 07 Logistique E | 0,22275 | 0,224491 | 0,61593 | OK | Non disponible |
| 08 RF statut B | 0,22038 | 0,219240 | 0,61420 | Échec | Non disponible |
| 08 RF statut E | 0,22170 | 0,219374 | 0,61412 | Échec | Non disponible |
| 09 XGB rang B | 450,54175 | 452,004120 | 0,14473 | Statique | Non disponible |
| 09 XGB rang E | 449,64575 | 451,198547 | 0,14669 | Statique | Non disponible |
| 10 Linéaire B | 450,66861 | 452,190174 | 0,14499 | Avertissement | Non disponible |
| 10 Linéaire E | 450,66817 | 452,190445 | 0,14499 | Avertissement | Non disponible |

### 2. Meilleurs modèles selon les résultats disponibles

| Objectif | Candidat provisoire | Justification et réserve |
|---|---|---|
| Temps | 06 XGBoost E | 78,556 min de MAE, R² 0,2576. Seulement 0,81 s de mieux que B. XGBoost non exécuté ici. |
| Statut | 07 Logistique B | F1 DNF 0,22457 et AUC 0,61599. Pour maximiser uniquement le rappel, 08 forêt B atteint 60,11 %. |
| Rang | 09 XGBoost E | MAE 451,199 places, Spearman 0,36696. Avantage faible sur la régression linéaire. |

Le choix est indicatif sur validation interne. **Meilleur modèle confirmé sur Test pour chaque objectif — Non disponible.**

### 3. Points forts

Séparation explicite des populations, traçabilité des index dans A, matrices creuses, transformations réutilisables, contrôle des deux variantes, distinction des DNF et archivage des essais. Les scores principaux concordent avec les essais et les diagnostics de classification.

### 4. Points faibles

Deux familles de données non interchangeables, compatibilité logicielle partielle, peu d’entrées indépendantes, absence de vérification hors échantillon final, classement brut difficile à interpréter et nombreuses fausses alertes. Les environnements et les preuves d’exécution ne sont pas homogènes.

### 5. Erreurs critiques à corriger

Dissocier ZIP A et artefacts M. Retrouver les partitions effectivement utilisées, vérifier leur indépendance et leur ordre, puis sécuriser le chargement des modèles. Interdire toute présentation des scores Val comme performance finale. Ne pas inverser Finisher et DNF dans l’interface.

### 6. Améliorations facultatives

Une fois le protocole stabilisé, examiner seuils et calibration, variables historiques antérieures, comparaison par compétition, incertitude des écarts appariés et estimation après la natation. Ces pistes n’ont pas été évaluées.

### 7. Tâches restantes

Attribuer un responsable de l’intégration des données et un responsable du bilan commun. Faire valider par chaque auteur le manifeste de ses six candidats. Fixer l’objectif métier, l’erreur tolérable, les profils de référence, la stratégie de conservation des données et la politique d’affichage des sorties aberrantes.

### 8. Feuille de route jusqu’à la livraison

| Étape future | Livrable et critère de passage |
|---|---|
| 1. Réconcilier | Source, index, matrices, encodeur et modèles reliés par des empreintes. Aucun écart de dimension ni d’ordre. |
| 2. Reproduire | Environnements isolés, douze tests de chargement, sorties de référence et reproduction des scores de validation sur le lot exact. Si M est introuvable, faire approuver un nouveau cycle avant toute comparaison. |
| 3. Figer | Décider des variantes, de la métrique primaire, du seuil DNF et d’un éventuel réajustement sur le Train complet sans consulter le Test. |
| 4. Évaluer | Bilan unique sur le Test légitime, comparaisons naïves sur les mêmes observations, matrices de confusion, erreurs en unités métier et limites. |
| 5. Intégrer | Contrat d’entrée, gestion des profils inconnus et des sorties impossibles, service de prédiction testé puis interface. |
| 6. Livrer | Démonstration reproductible sur un poste propre, versions verrouillées, rapport final, documentation et validation de l’équipe. |

### 9. Avis de maturité

Le projet constitue une expérimentation académique avancée. Il contient des modèles ajustés, des analyses et une démo partielle. La préparation initiale est reproductible avec la livraison A, mais le dépôt fusionné ne permet pas encore de relier sans ambiguïté les modèles à un Test indépendant. **La priorité est de réconcilier les données et les artefacts avant toute décision de déploiement.** Une démonstration pédagogique encadrée est envisageable. La fiabilité d’un outil individuel en conditions réelles n’est pas établie.
