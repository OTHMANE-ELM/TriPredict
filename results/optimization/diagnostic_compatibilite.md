# TriPredict — Diagnostic de compatibilité

22 décembre 2026 · Optimisation, partie 2 · Branche Othmane, révision `2083080`

**Recommandation pour V2 à V4** — Conserver les inscriptions, les cibles et le partage externe de la famille A d’Othmane. Partir des CSV intermédiaires avant imputation et encodage. Aucun problème bloquant détecté pour cet usage. Les matrices historiques A ont été préparées sur le Train complet. Elles donneraient à la future validation une influence sur la préparation.

La V1 reste un repère historique sur validation interne. Sa population M diffère de A. Une différence de score V1–V2 ne mesurera donc pas l’effet de l’optimisation.

## 1. Conservation et restauration

Le contrôle Python du [suivi](../../SUIVI_OPTIMISATION.md) vérifie d’abord l’empreinte du [manifeste initial](initial_inventory.csv), puis la présence, la taille et le SHA-256 de chaque fichier. Au début et à la fin, 131 fichiers conformes sur 131. Le manifeste n’a pas été régénéré.

| Source de restauration | Fichiers | Preuve et limites |
|---|---:|---|
| Git, révision `2083080` | 98 | Contrôle des objets Git et lecture en mémoire. 63 empreintes identiques directement, 35 après conversion LF vers CRLF comme dans la copie Windows. Cela couvre notamment les modèles et les prétraitements M. |
| ZIP local | 24 | Les 12 matrices NPZ et 12 cibles CSV de A sont identiques octet par octet aux entrées de l’archive. |
| CSV brut | 1 | La copie `Téléchargements/results.csv` a le même SHA-256 que `data/raw/results.csv`. |
| Intermédiaires | 6 | Les valeurs et index sont reconstructibles depuis le brut et le notebook 01. L’identité octet par octet après réécriture reste à vérifier en cas de restauration. |
| ZIP et audit Markdown | 2 | Hors Git. Aucune seconde copie vérifiée pour ces deux fichiers. |

Les 33 fichiers hors Git ne bénéficient donc pas tous d’une sauvegarde indépendante. Conserver en priorité le ZIP, l’audit, le brut et le manifeste sur un support distinct et privé. Pour une restauration, travailler dans un autre dossier, respecter les fins de ligne et vérifier les empreintes avant toute remise en place. Une extraction complète du ZIP sur le dépôt écraserait 12 fichiers M. Aucune restauration sur disque ni copie volumineuse effectuée.

## 2. Origine du mélange A et M

- `2a20638` livre les notebooks 01 à 04 et le module de préparation. Ils sont inchangés dans la révision examinée. Les matrices, les cibles, le brut et les intermédiaires sont ignorés par Git.
- `b158017` et `ac1b6af` apportent les travaux de modélisation. `59bea91` ajoute notamment les six listes et les six prétraitements M, intégrés par `2083080`. L’historique local de `data/` ne contient aucune version antérieure de ces douze fichiers. Git explique comment des fichiers suivis M coexistent avec des exports locaux A. Il ne prouve pas la chronologie des extractions locales.
- Les notebooks 05 à 10 chargent les matrices Train, les cibles et les listes depuis les mêmes chemins. Les sorties 10 et 12 des notebooks 05, 07 et 09 documentent les tailles M et les empreintes de validation sur les index d’origine. Les notebooks 06, 08 et 10 ne conservent pas les sorties correspondantes. Une empreinte de positions comme celle prévue en 06 ne suffit pas à identifier les inscriptions.

| Objectif | Train A | Train M documenté | Écart M − A | Colonnes A B / E | Colonnes M B / E | Noms propres à A / M en Baseline |
|---|---:|---:|---:|---:|---:|---:|
| Temps | 711 846 | 681 672 | −30 174 | 603 / 608 | 584 / 589 | 45 / 26 |
| Statut | 798 462 | 762 440 | −36 022 | 656 / 661 | 627 / 632 | 57 / 28 |
| Rang | 712 182 | 681 997 | −30 185 | 603 / 608 | 585 / 590 | 45 / 27 |

B et E désignent Baseline et Enriched. Les douze prétraitements examinés, six par famille, concordent avec leurs listes respectives et l’ordre de leur encodeur. Les métadonnées des douze modèles V1 donnent les largeurs M. Aucun ne correspond aux entrées A. La lecture des dimensions ne garantit pas le chargement des modèles.

Les variables sources et règles de remplacement enregistrées concordent. Les vocabulaires et statistiques apprises diffèrent. En Baseline, respectivement 576, 613 et 577 positions portent des noms différents sur la largeur commune. Les effectifs des standardiseurs Enriched confirment les six tailles Train du tableau. Pour le temps, la moyenne du milieu de tranche après imputation vaut 41,1694 ans dans A et 41,2568 dans M. Une simple permutation des lignes n’explique pas ces écarts d’effectifs. Ajouter des zéros ou couper des colonnes ne rétablirait pas leur sens.

**Origine non établie.** Un autre instantané du brut ou des filtres différents avant l’export pourraient changer la population. Aucun fichier local ne permet d’attribuer la différence à un filtre, une date ou une version précise. Il faudrait le brut M identifié, ses règles de préparation et les index ordonnés des partitions M. Un chevauchement entre Fit M et Test A reste possible. Ne jamais utiliser le Test A pour évaluer V1.

## 3. Vérification de bout en bout de A

Le CSV brut contient 1 096 719 inscriptions et 19 colonnes. Son SHA-256 est `ec01e85f5de206e9e9fc00c583e7e51b00656bb96a40f28a7998143a08efd78f`. Après retrait en mémoire de 12 doublons exacts, conversion des durées et harmonisation des libellés du notebook 01, les 1 096 707 index restants sont couverts une fois par le partage externe. Le tirage historique a été reproduit sur les index à des fins de contrôle uniquement, avec 20 % de Test, graine 42 et sans stratification.

| Population | Train | Test | Index communs | Athlètes identifiés communs | Courses communes |
|---|---:|---:|---:|---:|---:|
| Commune | 877 365 | 219 342 | 0 | 90 846 | 587 |
| Régression | 711 846 | 178 308 | 0 | 71 122 | 587 |
| Classification | 798 462 | 199 767 | 0 | 80 736 | 587 |
| Classement | 712 182 | 178 385 | 0 | 71 158 | 587 |

Après application séparée des filtres du notebook 01, les six fichiers intermédiaires concordent ligne par ligne, index uniques, ordre, 19 colonnes et valeurs absentes compris. Les douze fichiers de cibles concordent intégralement en ordre et en valeur, sans cible manquante.

- Temps — finishers avec `overallTime` strictement positif en secondes.
- Statut — `finishStatus` vaut 1 pour Finisher et 0 pour DNF. DNS, DQ et NC sont exclus.
- Rang — finishers avec `overallRank` positif, première place égale à 1.

Le ZIP `Ironman_Data_Processed.zip` porte l’empreinte `0da18968190cf48bd598edb6862846eb89574d595d5f6cac4ed69c7e443cca8f`. Ses 40 entrées passent le contrôle CRC. Seuls les six couples liste/prétraitement diffèrent des chemins locaux. Les sorties des notebooks 02, 03 et 04, cellules 171, 172 et 178 respectivement, confirment les dimensions A.

Les 12 matrices creuses CSR existantes ont une structure valide et des valeurs finies. Pour chaque ligne, les positions et valeurs des indicateurs ont été comparées aux modalités des intermédiaires selon l’encodeur du ZIP. Les cinq colonnes supplémentaires ont été vérifiées à partir de la division et des paramètres A, avec tolérance numérique pour l’âge standardisé. Aucun écart détecté. Aucune nouvelle matrice produite.

**Portée** — Le partage sépare les inscriptions. Des participations du même athlète peuvent être présentes des deux côtés et toutes les courses sont partagées. Les identifiants absents échappent au comptage. Ce protocole ne permet pas de conclure à une généralisation sur des athlètes ou des compétitions entièrement nouveaux.

## 4. Environnement commun proposé

| Composant | Environnement local | Proposition V2 à V4 |
|---|---|---|
| Python | 3.12.16 | 3.12.16 |
| NumPy | 2.5.5 | 2.5.5 |
| Pandas | 3.1.2 | 3.1.2 |
| SciPy | 1.18.1 | 1.18.1 |
| Scikit-learn | 1.10.0 | 1.10.0 |
| XGBoost | absent | 3.5.0 |
| Joblib | 1.6.0 | 1.6.0 |
| Matplotlib | 3.11.2 | 3.11.2 |
| Seaborn | 0.13.2 | 0.13.2 |
| ipykernel | 7.4.0 | 7.4.0 |

Le [fichier de dépendances](../../requirements_optimization.txt) reprend les versions qui lisent les données A et les bibliothèques graphiques locales. XGBoost reprend la version de `requirements_inference.txt`. Les imports installés réussissent. `uv pip check` ne signale aucun conflit sur 111 paquets. Le module pip est absent du noyau local. La simulation avec uv en mode `--dry-run --only-binary :all:` résout 45 paquets et propose uniquement l’ajout de XGBoost. Des avertissements de normalisation de métadonnées apparaissent pendant la résolution.

Aucune installation effectuée. Après validation, créer un environnement séparé et vérifier les imports, notamment XGBoost, avant les essais. La simulation ne teste pas son exécution. D’après l’[audit](../../AUDIT_COMPLET_TRIPREDICT.md), les deux forêts de classification V1 sérialisées sous Scikit-learn 1.8.0 échouent sous 1.10.0 et les deux régressions linéaires produisent un avertissement. Réserver un environnement historique distinct à leur éventuelle relecture.

## 5. Protocole à appliquer après validation

Les neuf dossiers existent localement et sont vides. Chaque racine `data/optimized/`, `models/optimized/` et `results/optimization/` contient `v2/`, `v3/` et `v4/`. Git ne conserve pas les répertoires vides.

1. Conserver les fichiers Train/Test externes A. Pour l’optimisation, lire uniquement `data/intermediate/<objectif>/train.csv` avec `index_col="index"`. Vérifier son empreinte dans le manifeste. Préserver l’ordre. Limiter les prédicteurs V2 à Country, Gender et Division avant départ. L’index reste une clé de contrôle.
2. Séparer une seule fois les index du Train de chaque objectif avec `train_test_split`, `test_size=0.20`, `random_state=42`, `shuffle=True`. Utiliser `stratify=y` pour la classification et `None` ailleurs. Aucune validation croisée.
3. Enregistrer l’ordre de tirage dans `data/optimized/v2/<objectif>/fit_index.csv` et `validation_index.csv`, une colonne `index` par fichier. Consigner dans les résultats V2 les effectifs, paramètres, versions et empreintes SHA-256 des fichiers, des cibles ordonnées et de la source. Vérifier unicité, intersection vide et couverture exacte du Train. Recharger ces mêmes index avec `.loc` pour tous les algorithmes et toutes les versions, sans nouveau tirage. Arrêter la comparaison si un contrôle échoue.
4. Apprendre sur Fit seul le mode du pays et les catégories de l’encodage One-Hot. Utiliser « Non renseigné » pour genre et division manquants et ignorer les modalités inconnues à la transformation. En V3, apprendre sur Fit seul les statistiques supplémentaires, la standardisation et la sélection. Appliquer les transformations figées à la validation. Ne réutiliser aucun prétraitement historique ajusté sur le Train entier.
5. Fixer les réglages de référence par algorithme, comparer les variables à réglages identiques puis régler V4 sur validation. Les critères principaux sont la MAE en minutes, le F1 DNF avec classe 0 et la MAE en places. Garder le Test fermé durant ces choix. Après gel des décisions, réserver une évaluation finale commune au Test A. Le contrôle d’intégrité de cette partie n’a calculé aucun score prédictif.

| Effectifs prévus par calcul, sans tirage interne | Fit | Validation |
|---|---:|---:|
| Régression | 569 476 | 142 370 |
| Classification | 638 769 | 159 693 |
| Classement | 569 745 | 142 437 |

La partie 3 attend la validation du choix de A et du protocole. Aucun modèle entraîné et aucune partition interne créée.
