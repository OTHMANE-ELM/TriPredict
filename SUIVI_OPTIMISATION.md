# TriPredict — Suivi de l’optimisation

**22 décembre 2026 · Parties 1 à 4 validées. Sélection et réglages V4 suspendus. Évaluation finale avant départ réalisée, en attente de validation. Le Test A a été consulté.**

## 1. Point de départ

L’équipe cherche à prédire avant le départ le temps final, l’abandon et le rang général. La nouvelle phase doit mesurer séparément l’apport de la création de variables (Feature Engineering), de leur sélection (Feature Selection) et du réglage des modèles. Une absence de gain ou une dégradation est aussi un résultat à présenter.

Le [suivi initial](SUIVI_MACHINE_LEARNING.md) consigne la validation des parties 1 à 17 et la réalisation de la partie 18 en attente de validation finale. Le [README](README.md) et le [guide de modélisation](GUIDE_MODELISATION.md) décrivent la livraison des données. Le [guide d’inférence](GUIDE_INFERENCE.md) couvre six candidats d’Aimad. L’[audit complet](AUDIT_COMPLET_TRIPREDICT.md) examine les douze candidats du dépôt fusionné. Ces documents correspondent à des étapes différentes.

## 2. Conservation de V1

Le [manifeste initial](results/optimization/initial_inventory.csv) recense les **131 fichiers** présents avant les ajouts sur la branche Othmane au commit `2083080`, soit **1 050 484 018 octets**. Il inclut les fichiers locaux ignorés par Git, l’audit déjà présent hors suivi Git, les documents et la configuration. Seuls les dossiers Git, l’environnement virtuel et les caches techniques sont hors périmètre.

On conserve notamment 11 notebooks, 12 modèles, 6 prétraitements, 6 listes de variables, 12 matrices, 12 fichiers de cibles, 6 CSV intermédiaires, le CSV brut, l’archive, 39 graphiques et les 12 CSV de résultats et de réglages. Chaque ligne donne le chemin relatif, la taille en octets et le SHA-256. Ce manifeste permet de détecter un changement. La restauration nécessite une copie des fichiers.

Empreinte SHA-256 du manifeste initial, à conserver sans le régénérer au fil des parties.

```text
39cd82573279ea45883ed071780340c01aa48b33f27ba2b17ecef27c37fa74a8
```

| Dossier réservé | Usage et règle Git |
|---|---|
| `notebooks/optimization/` | Nouveaux notebooks pédagogiques uniquement |
| `data/optimized/` | Données, indices et matrices, ignorés localement par Git |
| `models/optimized/` | Nouveaux modèles et prétraitements, ignorés localement par Git |
| `results/optimization/` | Tableaux de synthèse versionnables. Les matrices, objets binaires, archives usuelles et dossiers `predictions/` sont ignorés |
| `figures/optimization/` | Nouveaux graphiques de comparaison |

Les règles restent dans les nouveaux dossiers. Les chemins historiques sont en lecture seule pour cette phase. Ne pas relancer les cellules d’export initiales. Utiliser des sous-dossiers distincts par version et objectif.

### Contrôle à répéter à chaque étape

Exécuter ce code Python depuis la racine avec Python 3.12. Tout écart doit être expliqué avant de poursuivre.

```python
from pathlib import Path
import csv
import hashlib

inventaire = Path("results/optimization/initial_inventory.csv")
empreinte = "39cd82573279ea45883ed071780340c01aa48b33f27ba2b17ecef27c37fa74a8"
assert hashlib.sha256(inventaire.read_bytes()).hexdigest() == empreinte

with inventaire.open(encoding="utf-8") as fichier:
    lignes = list(csv.DictReader(fichier))

ecarts = []
for ligne in lignes:
    chemin = Path(ligne["path"])
    if not chemin.is_file() or chemin.stat().st_size != int(ligne["size_bytes"]):
        ecarts.append(chemin)
        continue
    with chemin.open("rb") as fichier:
        empreinte = hashlib.file_digest(fichier, "sha256").hexdigest()
    if empreinte != ligne["sha256"]:
        ecarts.append(chemin)

print(len(lignes), "fichiers contrôlés,", len(ecarts), "écart(s)", ecarts)
```

## 3. Performances historiques V1

**Tous les scores ci-dessous proviennent de la validation interne. Aucun score sur le Test indépendant n’est disponible.** Les douze candidats ont déjà fait l’objet de réglages. Baseline et Enriched désignent les entrées, V1 désigne l’étape historique.

| Objectif | Algorithme | Mesure de validation | Baseline | Enriched | Temps de fit B / E (s) |
|---|---|---|---:|---:|---:|
| Temps | Random Forest | MAE en minutes ↓ | 79,8684 | 79,4866 | 24,10 / 28,78 |
| Temps | XGBoost | MAE en minutes ↓ | 78,5691 | 78,5556 | 76,91 / 92,20 |
| Abandon | Régression logistique | F1 DNF ↑ | 0,224566 | 0,224491 | 2,55 / 4,05 |
| Abandon | Random Forest | F1 DNF ↑ | 0,219240 | 0,219374 | 87,38 / 158,62 |
| Rang | XGBoost | MAE en places ↓ | 452,0041 | 451,1985 | 3,10 / 3,60 |
| Rang | Régression linéaire | MAE en places ↓ | 452,1902 | 452,1904 | 4,45 / 5,36 |

Pour le temps, XGBoost gagne environ 0,81 seconde entre ses deux versions. La profondeur et le nombre d’arbres changent aussi. On ne peut donc pas attribuer cet écart aux cinq variables ajoutées. Pour le rang, XGBoost gagne moins d’une place sur une erreur moyenne supérieure à 450 places. Pour l’abandon, la logistique Baseline obtient le plus haut F1, avec seulement 14,68 % de précision et 47,79 % de rappel. La forêt Baseline atteint 60,11 % de rappel au prix de plus de fausses alertes.

### Lecture du registre

Le [registre des résultats](results/optimization/initial_results.csv) reprend les valeurs originales des six fichiers `*_results.csv`. Les champs `result_line` et `tuning_line` comptent l’en-tête comme ligne 1. Le registre indique le notebook, le modèle et la liste de variables. Une case vide signifie « non applicable ou non documenté ». Aucun score manquant n’est remplacé par zéro.

- Les mesures de validation incluent MAE et RMSE en secondes pour le temps, en places pour le rang, MAE en minutes pour le temps, R², Spearman pour le rang et les six métriques de classification. Les quatre effectifs de confusion viennent de l’audit §6, classe réelle puis prédite.
- `fit_score` reprend la mesure d’apprentissage de l’essai retenu dans `*_tuning.csv`. Son unité est celle de `fit_metric`. Les durées `training_time` et `prediction_time` sont en secondes pour l’ajustement retenu et la prédiction du lot de validation. Le matériel et le périmètre du chronométrage peuvent varier.
- `best_params` conserve le JSON publié. Dans le notebook 06, la limite de recherche est de 2 000 arbres avec arrêt après 50 tours sans progrès. Le CSV donne les tours utiles (1 788 et 1 650). Les paramètres historiques restent archivés tels quels.
- `n_features` est la largeur attendue par le modèle. `n_train` regroupe `n_fit` et `n_validation`. Les notebooks 05, 07 et 09 affichent ces tailles. Pour 08, on additionne l’effectif d’ajustement enregistré dans la forêt et celui de la matrice de confusion. Pour 06 et 10, les quatre lignes gardent leurs effectifs vides faute de preuve directe. Une taille identique ne prouverait pas l’identité des inscriptions.

## 4. Obstacles relevés dans l’audit

La famille **A** correspond aux matrices et cibles de la livraison de préparation. La famille **M** correspond aux modèles, aux prétraitements et aux listes de colonnes présents dans le dépôt fusionné. Le tableau présente les tailles M affichées par les notebooks d’Aimad, sans les extrapoler aux autres entraînements.

| Objectif | Train A | Colonnes A B / E | Train M | Fit M | Validation M | Colonnes M B / E |
|---|---:|---:|---:|---:|---:|---:|
| Temps | 711 846 | 603 / 608 | 681 672 | 545 337 | 136 335 | 584 / 589 |
| Abandon | 798 462 | 656 / 661 | 762 440 | 609 952 | 152 488 | 627 / 632 |
| Rang | 712 182 | 603 / 608 | 681 997 | 545 597 | 136 400 | 585 / 590 |

1. Les douze modèles attendent des largeurs différentes des matrices locales. L’ordre des modalités et les populations diffèrent aussi. Interdiction de tronquer, compléter ou réordonner arbitrairement les colonnes. Ne pas appliquer les modèles M au Test A.
2. La provenance exacte de M et la correspondance des index entre auteurs restent à établir. La graine 42 seule ne garantit pas le même tirage. Le Test A pourrait recouper le Fit M.
3. Le prétraitement historique a appris les modalités et statistiques sur tout le Train avant la validation interne. Cette validation a donc influencé la préparation. Elle a aussi servi à choisir les réglages.
4. Le découpage A par inscription partage 90 846 identifiants d’athlètes et 587 courses entre Train et Test. La généralisation à de nouveaux athlètes ou à des courses inédites reste incertaine.
5. L’audit signale deux forêts de classification incompatibles avec Scikit-learn 1.10.0, des objets en 1.8.0 et XGBoost absent de l’environnement local. Vérifier les versions dans un environnement isolé avant toute reprise.
6. La classe DNF est minoritaire et les scores pondérés ne sont pas calibrés. Le rang brut dépend du peloton. Les trois champs d’inscription décrivent peu le niveau sportif individuel.

## 5. Protocole initial et décision finale

Après validation de V3, l’équipe a suspendu les parties 5 et 6 pour cette approche. Le [protocole final](results/optimization/final/PROTOCOLE_FIGE.md) remplace les étapes prévues de sélection et de réglage. Le plan ci-dessous retrace la démarche initiale.

| Version | Expérience | Comparaison permise |
|---|---|---|
| V1 | Conserver les douze candidats et leurs réglages | Historique uniquement. Aucun gain calculé contre V2 si données ou protocole différents |
| V2 | Construire une référence harmonisée après résolution des incompatibilités, avec les trois champs de base et des réglages fixés à l’avance pour chaque algorithme | Point de départ commun |
| V3 | Mesurer d’abord les variables créées seules, puis sélectionner parmi les variables disponibles, sans changer les réglages | Création contre V2, puis sélection contre création seule |
| V4 | Garder les variables retenues de V3 et choisir les hyperparamètres sur validation | Réglage contre V3 et bilan cumulé contre V2 |

### Règles communes à V2, V3 et V4

- Confirmer avec l’équipe la prédiction avant départ. Garder les mêmes populations par objectif et les mêmes cibles. Temps positif en secondes chez les finishers, statut Finisher 1 ou DNF 0 hors DNS, DQ et NC, rang général entier positif chez les finishers classés.
- Retrouver les sources et index M ou faire valider une reconstruction cohérente depuis une seule livraison traçable. Préserver la séparation externe commune de la famille retenue après vérification de son indépendance. Si cette indépendance reste incertaine, suspendre le bilan Test.
- Dans chaque Train avant prétraitement, réserver une seule validation interne de 20 % avec la graine 42, stratifiée uniquement pour le statut. Conserver les 80 % restants pour l’ajustement. Aucune validation croisée. Enregistrer les index d’origine ordonnés, les cibles, leurs empreintes et la version de la source. Vérifier l’absence de chevauchement des inscriptions.
- Réutiliser exactement les mêmes lignes, dans le même ordre, pour chaque algorithme et chaque étape d’un objectif. Toute donnée absente doit être gérée sans changer la population comparée. Ajuster imputation, vocabulaire, standardisation et sélection sur le Fit seul. Appliquer les transformations figées à la validation.
- Partir de `Country`, `Gender` et `Division`. Distinguer les cinq dérivés historiques de la division des nouveaux ajouts en mesurant séparément leur contribution à réglages constants. Exclure noms, identifiants comme prédicteurs, résultats de la course, effectif final et informations futures. Si une variable historique est proposée, démontrer sa disponibilité avant chaque départ et l’absence de contribution du Test.
- Fixer les métriques, graines, règles de décision et réglages de référence avant les comparaisons. Garder le même algorithme dans chaque paire. Conserver le seuil de classification pendant la comparaison des variables. Documenter séparément tout changement de seuil. Limiter les essais et consigner aussi les échecs.
- Minimiser la MAE en minutes ou en places. Maximiser le F1 DNF avec la classe 0 comme événement. Suivre aussi RMSE, R², Spearman pour le rang, précision, rappel, accuracy, balanced accuracy, AUC DNF et confusion pour le statut. Publier les gains en unités réelles, ancienne MAE moins nouvelle MAE ou nouveau F1 moins ancien F1. Reporter temps, dimensions et paramètres à chaque étape.
- Une fois les choix figés, prévoir une seule évaluation finale des configurations retenues sur le même Test indépendant par objectif. Tout réajustement sur le Train complet devra suivre une règle commune décidée avant cette ouverture. Aucun retour au réglage selon le Test.

## 6. Feuille de route et validation

Chaque partie se termine par un contrôle des empreintes, une mise à jour de ce suivi et une validation explicite avant la suite. Garder des notebooks simples, une opération par cellule, avec commentaires courts et interprétations fondées sur les sorties.

| Partie | Travail et critère de fin | État |
|---|---|---|
| 1. Initialisation | Inventaire complet, 12 résultats sourcés, protections Git, protocole et contrôle final | Validée |
| 2. Compatibilité | Vérifier les sources, les cohortes, les variables et les versions. Famille A retenue | Validée |
| 3. Référence V2 | Figer les partitions, préparer sur Fit, consigner les paramètres de référence et scores de validation des six couples objectif/algorithme | Validée |
| 4. Création en V3 | Documenter disponibilité et calcul des variables, mesurer chaque ajout contre la référence à réglages fixes | Validée |
| 5. Sélection en V3 | Justifier les variables conservées, publier dimensions, scores et coûts avant et après sélection | Suspendue |
| 6. Réglages V4 | Comparer les essais à variables fixes, justifier les paramètres retenus sur validation et figer le plan final | Suspendue |
| 7. Bilan | Vérifier l’indépendance, évaluer une fois sur Test, présenter écarts, limites et reproductibilité | Réalisé, validation attendue |

## 7. Journal des résultats et contrôles

**22 décembre 2026 — Partie 1.** Les six fichiers de résultats fournissent 12 combinaisons distinctes, chacune rapprochée de son meilleur essai parmi les 48 lignes de réglage. Les métriques et durées publiées concordent. Les 12 chemins de modèle existent et leurs largeurs correspondent aux listes M. Huit lignes disposent d’effectifs documentés ou reconstitués. Les quatre autres restent signalées.

Le contrôle Git ignore les exemples de données, modèles, matrices et prédictions volumineuses. Les deux CSV de synthèse sont visibles par Git. Les 131 tailles et empreintes initiales ont été contrôlées après création, sans fichier absent ni différence. Aucun entraînement, changement de matrice, calcul de score sur le Test, commit ou push.

**22 décembre 2026 — Partie 2 réalisée, en attente de validation.** Voir le [diagnostic de compatibilité](results/optimization/diagnostic_compatibilite.md) et les [versions proposées](requirements_optimization.txt).

- Conservation vérifiée au début et à la fin sur les 131 fichiers, aucun écart. Git couvre 98 fichiers. Le ZIP contient les 24 matrices et cibles A et une seconde copie du brut est identique. Les six intermédiaires sont reconstructibles en valeurs. Aucune seconde copie du ZIP et de l’audit n’a été vérifiée.
- Les six CSV intermédiaires correspondent au brut nettoyé sur les 19 colonnes et les index ordonnés. Les 12 cibles et les 12 matrices concordent avec la livraison A. Les effectifs Train/Test sont de 711 846 / 178 308 pour le temps, 798 462 / 199 767 pour le statut et 712 182 / 178 385 pour le rang. Aucun index partagé. Le partage commun conserve 90 846 athlètes identifiés et 587 compétitions en commun.
- Git introduit les listes et prétraitements M dans le commit `59bea91`. Les largeurs des 12 modèles correspondent à M. Les sources exactes des écarts de population restent inconnues. V1 reste historique, sans comparaison directe avec V2.
- Recommandation pour V2 à V4 — conserver le partage externe A et repartir des Train intermédiaires, avant imputation et encodage. Réserver 20 % en validation, graine 42, stratification uniquement pour le statut. Figer les deux listes ordonnées d’index par objectif dans `data/optimized/v2/` et vérifier leurs empreintes avant réutilisation. Préparation sur Fit seul, aucune validation croisée ni optimisation sur Test.
- Environnement proposé séparé sous Python 3.12.16, NumPy 2.5.5, Pandas 3.1.2, SciPy 1.18.1, Scikit-learn 1.10.0, Joblib 1.6.0, Matplotlib 3.11.2, Seaborn 0.13.2 et ipykernel 7.4.0. XGBoost 3.5.0 est le seul ajout prévu. Résolution simulée réussie, exécution XGBoost à vérifier. Le problème de lecture des forêts V1 sous 1.10.0 reste distinct.
- Neuf dossiers V2 à V4 préparés et vides. Aucune installation, nouvelle matrice, séparation interne, modélisation ou évaluation prédictive. Aucun commit ni push.

**22 décembre 2026 — Partie 3 réalisée, en attente de validation.** La partie 2 est validée et la famille A est officiellement retenue. Voir le [bilan complet avec empreintes](results/optimization/v2/BILAN_REFERENCE_V2.md) et le [registre V2](results/optimization/v2/reference_results.csv).

Le noyau `tripredict-optimization` utilise Python 3.12.16 dans `.venv_optimization`, créé avec uv et ignoré par Git. Les versions prévues en partie 2 sont installées. Les 45 paquets, les imports et l’essai synthétique XGBoost 3.5.0 ont été vérifiés. L’environnement historique reste inchangé.

Les [notebooks 11 à 14](notebooks/optimization/) sont exécutés et conservent leurs sorties. Le notebook 11 initialise les partitions une seule fois. Chaque Train intermédiaire a été séparé avec 20 % de validation, mélange, graine 42 et stratification pour le statut seul. Les index ordonnés, disjoints et exhaustifs de `data/optimized/v2/<objectif>/` sont définitifs pour V2 à V4. Recharger par index et contrôler les empreintes avant chaque expérience.

| Objectif | Fit | Validation | Colonnes CSR | Catégories inconnues en validation, lignes concernées |
|---|---:|---:|---:|---:|
| Temps | 569 476 | 142 370 | 571 | 36 |
| Statut | 638 769 | 159 693 | 616 | 40 |
| Rang | 569 745 | 142 437 | 557 | 50 |

Chaque préparation apprend sur Fit seul le mode du pays (United States) et l’encodage One-Hot. Gender et Division absents prennent « Non renseigné ». Les modalités inconnues laissent le bloc correspondant à zéro. Relecture des 24 fichiers et comparaison intégrale des matrices et cibles avec les lignes sources réussies.

### Réglages à conserver en V3

- Forêts de régression et de classification — 40 arbres, profondeur 14, feuille minimale 10, `max_features` de 0,3 pour le temps et `sqrt` pour le statut.
- XGBoost pour le temps et le rang — 100 arbres, profondeur 5, taux 0,1, méthode hist, objectif reg:squarederror.
- Logistique — 500 itérations maximum. Logistique et forêt de classification avec `class_weight="balanced"`, DNF = 0 et seuil 0,5.
- Régression linéaire avec intercept et une tâche. Deux tâches pour les forêts et XGBoost. Graine 42 lorsque disponible. Paramètres complets conservés dans le registre.

### Résultats V2

| Mesure | Modèle | Fit | Validation | Durée d’ajustement (s) |
|---|---|---:|---:|---:|
| MAE minutes | Médiane | 91,82 | 91,93 | 0,018 |
| MAE minutes | Random Forest | 80,27 | 80,44 | 47,39 |
| MAE minutes | XGBoost | 79,33 | 79,47 | 6,68 |
| F1 DNF | Majoritaire | 0 | 0 | 0,001 |
| F1 DNF | Logistique | 0,2236 | 0,2249 | 2,83 |
| F1 DNF | Random Forest | 0,2182 | 0,2176 | 16,69 |
| MAE places | Médiane | 489,62 | 490,09 | 0,010 |
| MAE places | Linéaire | 450,37 | 451,20 | 9,14 |
| MAE places | XGBoost | 452,23 | 452,95 | 6,19 |

Les écarts Fit–Validation sont faibles. Les erreurs restent élevées et la précision DNF de la logistique est de 14,07 %. Le modèle linéaire donne la plus faible MAE de rang mais 636 prédictions négatives en validation, contre 5 pour XGBoost. Aucun rang corrigé. V1 reste une référence historique distincte.

**Difficultés et contrôles.** Faible espace disponible sur le disque système, fichiers temporaires des exécutions dirigés vers le disque du projet. Avertissements Jupyter de transport TCP et de boucle Windows sans interruption. Entraînements successifs. Six modèles rechargés avec leur préparation, 100 prédictions vérifiées par modèle, six figures conservées. Aucun changement des paramètres selon les scores. Aucun Test prédictif, aucune validation croisée, aucun commit ni push. Les deux contrôles du manifeste donnent 131 fichiers conformes sur 131.

**22 décembre 2026 — Partie 4 réalisée, validation attendue.** La construction de la référence V2 est officiellement validée. Les [notebooks 15 à 18](notebooks/optimization/) conservent les sorties. Le [bilan V3](results/optimization/v3/BILAN_FEATURE_ENGINEERING_V3.md) présente l’ensemble des résultats, y compris les régressions de performance. Le [registre comparatif](results/optimization/v3/comparison_v2_v3.csv) permet de retrouver les deux partitions de chaque essai.

### Variables et contrôles

- Même famille A, mêmes index ordonnés et mêmes cibles que V2. Aucun tirage, réglage, validation croisée ou accès au Test pour la modélisation. Les six configurations sont reprises à l’identique, y compris la pondération équilibrée et le seuil DNF de 0,5.
- Enriched reprend Age_mid, Is_professional, Is_relay, Age_absent et Division_incertaine. Le milieu est imputé à 42 et standardisé selon chaque Fit. Les fréquences, échelles et remplacements restent propres au Fit. Les valeurs inédites ont une fréquence nulle.
- Les trois essais V3.2 isolent Age_squared, les fréquences de Country et Division, puis Gender_Age, Country_Division et Gender_Professional sur la base Enriched. Le dernier essai réunit les onze ajouts. Country_Division utilise la fréquence conjointe pour limiter la largeur. Gender_frequency est documenté sans entraînement dédié. Voir le [dictionnaire](results/optimization/v3/feature_dictionary.csv).
- Historique bloqué. Le ZIP original relie les 587 courses à une année sans date exacte. Le tri des raceID inverse la progression des années 48 fois. L’application ne dispose pas de l’identité et des résultats antérieurs vérifiés. Aucun nombre de départs, temps moyen ou meilleur temps, taux DNF, rang moyen, moyenne par discipline ou indicateur de présence d’historique n’a été fabriqué.
- Les six blocs d’ajouts ont été recalculés à partir des préparations sauvegardées, sans écart. Les 30 modèles ont été entraînés successivement et rechargés. Les fichiers V2 sont protégés par un [relevé SHA-256](results/optimization/v3/integrity_v2.csv) pris avant les essais. Les 12 empreintes antérieures des index et cibles concordent. Contrôles initiaux et finaux conformes sur les 131 fichiers historiques et conservation des 46 fichiers du relevé V2.

### Validation interne par algorithme

MAE en minutes pour le temps, F1 DNF pour les abandons, MAE en places pour le rang. Les trois familles intermédiaires sont ajoutées séparément à Enriched.

| Objectif | Modèle | V2 | Enriched | Carré | Fréquences | Interactions | Combiné |
|---|---|---:|---:|---:|---:|---:|---:|
| Temps | RandomForestRegressor | 80,437155 | 79,845897 | 79,850331 | 79,336191 | 79,635494 | 79,279927 |
| Temps | XGBRegressor | 79,474512 | 79,069320 | 79,069320 | 78,870451 | 79,050317 | 78,868685 |
| Abandons | LogisticRegression | 0,224877 | 0,224758 | 0,224696 | 0,224777 | 0,224626 | 0,224813 |
| Abandons | RandomForestClassifier | 0,217599 | 0,221195 | 0,222678 | 0,220222 | 0,219370 | 0,218544 |
| Classement | LinearRegression | 451,202698 | 451,202637 | 451,260376 | 451,212036 | 451,189453 | 451,878754 |
| Classement | XGBRegressor | 452,954773 | 451,322845 | 451,322845 | 450,499847 | 451,228607 | 450,571533 |

## Pistes pour la partie 5

Examiner les fréquences en priorité pour le temps et le rang avec XGBoost. Le bloc combiné gagne 36,35 secondes pour le temps face à V2, mais seulement 0,11 seconde face à Enriched avec fréquences. Pour le rang, les fréquences avec Enriched gagnent 2,45 places sur XGBoost V2. Le bloc complet dégrade la régression linéaire de 0,676 place et produit une valeur extrême d’environ −38 846. Examiner les dépendances entre colonnes et le traitement des modalités rares.

Pour le statut, aucune variante ne dépasse le F1 de la logistique V2. La forêt gagne 0,508 point de F1 avec Enriched et le carré mais son rappel recule de 56,52 % à 36,91 %. Comparer le coût en abandons manqués et en fausses alertes. Les faibles écarts sur une validation unique restent exploratoires. Aucune sélection formelle ni modification du seuil dans cette partie.

## 8. Évaluation finale avant départ

Les parties 1 à 4 sont validées. Les [onze configurations](results/optimization/final/configurations.csv) ont été figées avant le Test. La logistique V2 est conservée une seule fois. Les quatre notebooks 19 à 22 sont exécutés. Voir le [bilan final](results/optimization/final/BILAN_EVALUATION_FINALE.md) et les [mesures consolidées](results/optimization/final/comparison_final.csv).

Les index externes A sont disjoints et les cibles concordent dans leur ordre d’origine. Le Train complet a servi à réapprendre chaque préparation et les 11 modèles, avec les paramètres figés et un seuil de 0,5 pour DNF = 0. Les objets sont conservés dans `models/optimized/final/`. Aucun modèle M appliqué à A. V1 reste une validation historique sans comparaison directe. Les configurations V3 sont le bloc combiné pour la forêt de temps, les fréquences pour les deux XGBoost, le carré avec Enriched pour la forêt de classification et les interactions pour le rang linéaire.

**Temps final · MAE en min**

| Modèle | Validation | Test | Test − Validation | Gain V3 sur V2 en validation | Gain V3 sur V2 sur Test |
|---|---:|---:|---:|---:|---:|
| Naïf | 91,929630 | 91,794476 | -0,135154 | — | — |
| V2 Forêt | 80,437155 | 80,328824 | -0,108331 | — | — |
| V3 Forêt | 79,279927 | 79,127977 | -0,151950 | 1,157228 | 1,200847 |
| V2 XGBoost | 79,474512 | 79,401619 | -0,072892 | — | — |
| V3 XGBoost | 78,870451 | 78,776921 | -0,093530 | 0,604061 | 0,624699 |

**Détection des abandons · F1 DNF**

| Modèle | Validation | Test | Test − Validation | Gain V3 sur V2 en validation | Gain V3 sur V2 sur Test |
|---|---:|---:|---:|---:|---:|
| Naïf | 0,000000 | 0,000000 | 0,000000 | — | — |
| V2 Logistique | 0,224877 | 0,221993 | -0,002884 | — | — |
| V2 Forêt | 0,217599 | 0,217747 | 0,000147 | — | — |
| V3 Forêt | 0,222678 | 0,219520 | -0,003158 | 0,507886 | 0,177353 |

Les deux dernières colonnes sont en points de F1. Les trois premières sont sur l’échelle 0 à 1.

**Classement général · MAE en places**

| Modèle | Validation | Test | Test − Validation | Gain V3 sur V2 en validation | Gain V3 sur V2 sur Test |
|---|---:|---:|---:|---:|---:|
| Naïf | 490,092539 | 488,400275 | -1,692264 | — | — |
| V2 Linéaire | 451,202698 | 449,328217 | -1,874481 | — | — |
| V3 Linéaire | 451,189453 | 449,324768 | -1,864685 | 0,013245 | 0,003448 |
| V2 XGBoost | 452,954773 | 450,753784 | -2,200989 | — | — |
| V3 XGBoost | 450,499847 | 448,566589 | -1,933258 | 2,454926 | 2,187195 |


Le gain de la forêt sur le temps passe de 1,16 minute en validation à 1,20 minute sur Test. Pour XGBoost, les fréquences gagnent 0,62 minute sur Test et 2,19 places au classement. Sur les abandons, la légère hausse de F1 de la forêt s’accompagne d’une baisse du rappel de 11,01 points sur Test. La logistique V2 atteint le plus haut F1 DNF des configurations figées.

Les écarts restent modestes par rapport aux erreurs individuelles. Les onze ajouts sont construits à partir des trois champs initiaux. Aucun n’observe le niveau d’entraînement, la forme du jour ou les conditions de course. L’effet de nouvelles sources sportives reste à étudier. Les résultats de V1 restent séparés.

Le rappel DNF de la forêt avait reculé de 56,52 % à 36,91 % en validation. Sur Test, V3 manque 2 307 abandons supplémentaires et évite 19 566 fausses alertes. Le rang XGBoost V3 comporte 70 valeurs négatives contre 4 en V2, conservées sans correction.

Les fichiers antérieurs restent inchangés. Les 131 fichiers V1 et les 46 fichiers du relevé V2 concordent. En l’absence de manifeste V3 antérieur, un relevé avant/après couvre 85 fichiers V3. Les modèles finaux et leurs préparations ont été rechargés. Les colonnes absentes du registre historique restent vides dans la comparaison. Aucun réglage sur Test, validation croisée, commit ou push.

**État final** — Validation attendue. Les [trois perspectives](results/optimization/final/PERSPECTIVES_AMELIORATION.md) ont été étudiées sans nouvelle expérimentation. Le Test A est désormais consulté.
