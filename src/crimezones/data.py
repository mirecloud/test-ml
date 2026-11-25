from pathlib import Path

import pandas as pd

CATEGORIES = {
    "Vol dans / sur véhicule à moteur": "vol_dans_vehicule",
    "Introduction": "introduction",
    "Méfait": "mefait",
    "Vol de véhicule à moteur": "vol_vehicule",
    "Vols qualifiés": "vol_qualifie",
    "Infractions entrainant la mort": "mort",
}
QUARTS = ["jour", "soir", "nuit"]
COLONNES = ["CATEGORIE", "DATE", "QUART", "PDQ", "X", "Y", "LONGITUDE", "LATITUDE"]
DEBUT_TEST = pd.Timestamp("2024-01-01")


def load_data(path: Path) -> pd.DataFrame:
    """Load the crime data from a CSV file and preprocess it.

    Args:
        path (Path): The path to the CSV file containing the crime data. """
    
    df = pd.read_csv(path, usecols=COLONNES)
    unknown = set(df["CATEGORIE"]) - set(CATEGORIES.keys())

    if unknown:
       raise ValueError(f"Catégories inconnues : {unknown}")


    df = df[df["CATEGORIE"].isin(CATEGORIES.keys())]
    df["CATEGORIE"] = df["CATEGORIE"].map(CATEGORIES)
    df["DATE"] = pd.to_datetime(df["DATE"])
    df["QUART"] = pd.Categorical(df["QUART"], categories=QUARTS, ordered=True)
    return df
