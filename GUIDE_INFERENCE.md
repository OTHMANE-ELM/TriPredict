# TriPredict · Prédire avec les six candidats d’Aimad

Les modèles sont déjà ajustés sur 80 % du Train. Ils ont été comparés sur les 20 % restants, avec une graine de 42 et une stratification pour la classification. **La sélection finale avec Amine reste à réaliser.** Le Test est réservé au bilan commun.

## Installation

Depuis la racine du clone de la branche Aimad, utiliser Python 3.14 standard (testé sous Windows avec 3.14.4, hors variante free-threaded). Réutiliser un environnement compatible ou créer le dossier .venv avec la première commande.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements_inference.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m ipykernel install --user --name tripredict-aimad --display-name TriPredict-Aimad
```

Dans VS Code avec les extensions Python et Jupyter, ouvrir `notebooks/Demo_Aimad.ipynb`, sélectionner le noyau **TriPredict-Aimad** et exécuter les cellules dans l’ordre. Modifier les trois valeurs de la section « Votre profil » puis relancer cette cellule. Les sections de validation et d’exemples individuels sont facultatives et ignorées en l’absence des fichiers Train.

## Intégration en Python

Exécuter cet exemple à la racine du dépôt dans l’environnement configuré. Charger uniquement des fichiers Joblib de confiance. Leur ouverture peut exécuter du code.

```python
from pathlib import Path
import joblib
import pandas as pd
from notebooks.ironman_preparation import transformer

profil = pd.DataFrame([{"Country": "Morocco", "Gender": "Male", "Division": "M25-29"}])
for objectif, nom in [("regression", "random_forest"),
                      ("classification", "logistic_regression"),
                      ("ranking", "xgboost")]:
    for version in ("baseline", "enriched"):
        dossier = Path("data/processed") / objectif / version
        prep = joblib.load(dossier / "preprocessing.joblib")
        modele = joblib.load(Path("models") / objectif / f"{nom}_{version}.joblib")
        colonnes = pd.read_csv(dossier / "feature_names.csv")["feature"].tolist()
        X = transformer(profil, prep).tocsr().astype("float32")
        if (prep["version"] != version or colonnes != list(prep["colonnes"])
                or X.shape[1] != len(colonnes) or len(colonnes) != modele.n_features_in_):
            raise ValueError("Modèle et prétraitement incompatibles")
        prediction = modele.predict(X)[0]
        print(objectif, version, prediction)
        if objectif == "classification":
            indice = list(modele.classes_).index(0)
            print("Score DNF", modele.predict_proba(X)[0, indice])
```

Utiliser les libellés du projet pour le pays, le genre (par exemple Male ou Female) et la division (par exemple M25-29 ou F30-34). Le module nettoie les libellés, remplace les valeurs manquantes et applique l’encodage appris. Une catégorie inconnue donne un bloc indicateur nul. La version enriched ajoute le milieu standardisé de la tranche d’âge et quatre indicateurs issus de la division. Conserver la matrice creuse et l’ordre des colonnes. Chaque couple objectif/version possède son propre prétraitement. Aucun ajustement ni dataset supplémentaire n’est nécessaire.

## Lecture des résultats et limites

| Objectif | Meilleur candidat en validation | Mesure | Sortie |
|---|---|---|---|
| Temps | Random Forest enriched | MAE de 79,49 min | Secondes, converties en heures, minutes et secondes dans la démo |
| Abandon | Régression logistique baseline pondérée | F1 DNF de 0,2246 | 0 pour DNF, 1 pour Finisher |
| Rang | XGBoost enriched | MAE de 451,20 places | Rang estimé, arrondi dans la démo |

Le temps et le rang supposent une arrivée. Les trois entrées ne décrivent ni le niveau individuel ni les conditions de course. Les erreurs moyennes sont importantes et les écarts entre versions faibles. Le score DNF pondéré ne constitue pas une probabilité calibrée. En validation, environ 15 % des alertes DNF correspondent à un abandon réel. Le prétraitement a été ajusté sur tout le Train avant la séparation interne. Ces chiffres ne mesurent donc pas la performance sur le Test indépendant.
