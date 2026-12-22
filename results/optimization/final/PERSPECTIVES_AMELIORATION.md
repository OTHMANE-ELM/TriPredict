# TriPredict — Perspectives d’amélioration

Étude de faisabilité uniquement. Aucun modèle, découpage ou prédicteur supplémentaire n’a été produit. Les comptages proviennent du Train A de classification, avant toute consultation de résultats de ces approches.

## Ce que permettent les fichiers locaux

L’archive originale contient `results.csv`, `races.csv` et `series.csv`. L’empreinte du premier correspond au brut A. Les 587 clés distinctes `races.id` couvrent toutes les valeurs de `raceID` du Train. Les 69 valeurs de `races.seriesID` correspondent aux 69 clés uniques de `series.id`. Les jointures seraient de type plusieurs vers un, avec contrôle du nombre de lignes et de leur ordre.

| Source | Utilisation envisageable | Limites |
|---|---|---|
| races.csv | Année de la course, rattachement à la série | Pas de jour, mois ou heure. L’ordre de raceID n’est pas chronologique. |
| series.csv | Localité et continent si l’édition et le lieu sont confirmés à la date de prédiction | Une série peut évoluer. Les libellés ne mesurent ni dénivelé, ni météo, ni difficulté. |
| results.csv | Profil de l’inscription et, selon le scénario, observations passées ou chronos déjà enregistrés | Les performances, rangs et statuts définitifs de la course en cours restent indisponibles au départ. |

Exclure les liens et identifiants bruts des entrées. Réserver `finishers`, `dnf`, `dq`, `male1st` et `female1st` de l’édition aux analyses rétrospectives. Les nombres de places qualificatives Kona ne sont admissibles que si une source datée garantit leur publication avant la prédiction. Pour une édition future, une statistique de série ne peut exploiter que des éditions antérieures admissibles.

## A. Avant départ avec historique annuel

**Population.** Garder tous les profils éligibles à chaque tâche, débutants compris. Dans le Train de classification, 60 559 inscriptions sur 798 462 n’ont pas d’identifiant d’athlète. Elles restent sans rapprochement automatique. Une identité vérifiée serait nécessaire dans l’application, par exemple avec un historique fourni par l’utilisateur. Ne pas rapprocher les personnes par leur seul nom.

**Variables et cibles.** Ajouter au profil le nombre de départs connus, les temps moyens et meilleurs temps valides, le taux de DNF parmi Finisher et DNF, les rangs et temps par discipline des courses antérieures. Estimer le temps final et le rang des finishers éligibles ou distinguer DNF et Finisher. Les temps et rangs manquants des abandons ne valent pas zéro.

**Antériorité.** Pour une inscription de l’année Y, seules les lignes du même athlète de l’année strictement inférieure à Y peuvent contribuer. Exclure toutes les participations de Y, y compris celles potentiellement plus anciennes. Sur Fit comme sur Validation, limiter les sources au Fit autorisé. Pour un éventuel bilan futur, utiliser uniquement le Train autorisé et jamais des résultats du Test. Si le taux de DNF est souhaité pour le temps ou le rang, les seuls finishers ne suffisent pas. Il faudrait définir un historique commun de départs dont les index autorisés respectent aussi la partition de la tâche évaluée.

**Limites.** Une absence d’historique dans la base peut correspondre à un débutant, à un défaut d’identification ou à une couverture partielle. Prévoir un indicateur de disponibilité, une imputation apprise uniquement sur Fit et un bilan séparé avec et sans historique. L’année suffit pour cette variante restrictive. Elle ne permet pas de reconstituer la succession complète des courses.

## B et C. Prédiction en course

Les comptages ci-dessous utilisent des temps strictement positifs comme indice de passage. Il s’agit de bornes pratiques pour l’étude, sans preuve qu’un flux de chronométrage en direct était effectivement disponible. Les cibles de temps et rang concernent les finishers avec valeur positive. Les deux dernières colonnes peuvent concerner les mêmes personnes.

| Condition dans le Train A | Lignes | DNF | Finisher | Temps final valide | Rang valide |
|---|---:|---:|---:|---:|---:|
| Finisher ou DNF | 798 462 | 84 568 | 713 894 | 711 846 | 712 182 |
| Natation positive | 757 404 | 62 039 | 695 365 | 694 751 | 695 077 |
| Natation et vélo positifs | 729 187 | 36 869 | 692 318 | 691 800 | 692 065 |

Les 18 659 inscriptions avec vélo positif sans natation positive montrent qu’un temps absent ne suffit pas à dater un abandon. Vérifier le format de course, les annulations de segment, les puces et les heures de passage avant de définir la population à risque.

### B. À la sortie de natation

- **Moment et population.** Déclencher la prédiction après un passage natation confirmé, chez les participants encore en course. Le DNF cible est un abandon ultérieur. Une personne ayant abandonné avant le passage ne peut pas faire partie de ce groupe.
- **Entrées.** Profil, contexte connu, temps de natation et, si disponible, temps réellement écoulé au passage. Un classement de natation recalculé après le dernier nageur peut révéler des informations futures. Un rang provisoire devrait être calculé avec les seuls passages déjà reçus.
- **Cibles.** Temps total ou durée restante, rang final parmi les classés et abandon après la natation. Le temps restant nécessite une origine temporelle cohérente pour chaque départ.
- **Fuites à éviter.** Temps vélo ou course à pied, temps final, rang définitif, nombre de finishers, présence d’un chrono ultérieur et statut final comme entrée. La disponibilité du vélo ne doit pas conditionner l’éligibilité à cette étape.

### C. À la sortie du vélo

- **Moment et population.** Prédire après un passage vélo confirmé pour les participants encore en course. Distinguer les formats modifiés et les chronos incomplets. La règle provisoire des deux temps positifs exclut les lignes sans mesure natation.
- **Entrées.** Informations de B et durée vélo déjà enregistrée. Utiliser le temps écoulé réel s’il est horodaté. La somme natation + vélo peut omettre une transition. Ne pas déduire une transition en soustrayant les segments du temps final.
- **Cibles.** Temps restant incluant les transitions à venir, temps total, rang final ou DNF après le vélo. Les 36 869 DNF observés avec les deux temps positifs ne prouvent pas que l’heure d’abandon est connue.
- **Fuites à éviter.** Temps de course à pied, classement vélo définitif indisponible en direct, résultats finaux et toute statistique reposant sur des passages futurs. Les participants ayant abandonné avant le vélo sont hors de la population visée.

## Priorités proposées

Si l’application doit répondre avant le départ, vérifier d’abord la couverture des historiques annuels et la possibilité de les fournir au moment de la demande. Pour un suivi en direct, B offre une réponse plus tôt et C dispose de plus de mesures mais intervient plus tard sur une population plus restreinte. Un gain prédictif reste une hypothèse dans les trois cas.

Une comparaison future devra séparer l’effet des nouvelles informations de celui du changement de population. Comparer au profil seul sur les mêmes inscriptions admissibles au même instant, en conservant aussi un bilan de couverture. Le Test A ayant désormais été consulté, prévoir une évaluation indépendante réservée à la future étude, idéalement sur des éditions ultérieures pour une cible prospective. Aucun de ces travaux n’est engagé.
