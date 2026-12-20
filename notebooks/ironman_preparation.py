"""Appliquer les paramètres de la partie 17 à de nouvelles inscriptions."""

import pandas as pd
from scipy.sparse import csr_matrix, hstack

correspondances_pays = {
    "UNITED STATES": "United States", "KOREA": "Korea", "korea": "Korea",
    "South KOREA": "South Korea", "South korea": "South Korea",
    "INDIA": "India", "BAHRAIN": "Bahrain", "ISLE OF MAN": "Isle of Man",
    "Isle Of Man": "Isle of Man", "CYPRUS": "Cyprus", "REINO UNIDO": "Reino Unido",
    "ALEMANIA": "Alemania", "FRANCIA": "Francia", "SUECIA": "Suecia",
    "UZBEKISTAN": "Uzbekistan", "RUSSIAN": "Russian", "CAMBODIA": "Cambodia",
    "GHANA": "Ghana", "GREENLAND": "Greenland", "MALTA": "Malta",
    "CAYMAN ISLANDS": "Cayman Islands", "Slovak republic": "Slovak Republic",
    "korea republic of": "Korea republic of", "us": "US", "POLONIA": "Polonia",
    "JAMAICA": "Jamaica", "LITHUANIA": "Lithuania", "SAUDI ARABIA": "Saudi Arabia",
    "SAINT LUCIA": "Saint Lucia", "ANGOLA": "Angola", "GUADELOUPE": "Guadeloupe",
    "MALDIVES": "Maldives", "IRAN": "Iran", "SERBIA": "Serbia", "NEDERLAND": "Nederland"
}
correspondances_division = {"Relay": "RELAY"}


def transformer(donnees, preparation):
    """Lire les trois entrées avant départ et conserver l'ordre des lignes."""
    x = donnees[preparation["variables"]].astype("str")
    for colonne in x:
        x[colonne] = x[colonne].str.strip()
    x["Country"] = x["Country"].replace(preparation["pays"])
    x["Division"] = x["Division"].replace(preparation["divisions"])

    valeurs = x.fillna(preparation["remplacements"])
    base = preparation["encodeur"].transform(valeurs)
    if preparation["version"] == "baseline":
        return base

    # Lire la division avant le remplacement des valeurs manquantes
    division = x["Division"]
    bornes = division.str.extract(preparation["motif_age"]).astype("float32")
    milieu = (bornes[0] + bornes[1]) / 2
    age = milieu.fillna(preparation["mediane_age"]).to_frame("Age_mid")
    age_standardise = preparation["scaler"].transform(age)

    pro = division.isin(preparation["professionnels"])
    relais = division.isin(preparation["relais"])
    indicateurs = pd.DataFrame({
        "Is_professional": pro,
        "Is_relay": relais,
        "Age_absent": milieu.isna(),
        "Division_incertaine": milieu.isna() & ~pro & ~relais
    })
    codes = indicateurs[preparation["binaires"]].to_numpy(dtype="int8")
    return hstack([base, csr_matrix(age_standardise), csr_matrix(codes)], format="csr")
