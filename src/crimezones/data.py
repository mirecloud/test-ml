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
        path (Path): The path to the CSV file containing the crime data."""

    df = pd.read_csv(path, usecols=COLONNES)
    unknown = set(df["CATEGORIE"]) - set(CATEGORIES.keys())

    if unknown:
        raise ValueError(f"Catégories inconnues : {unknown}")

    df["CATEGORIE"] = df["CATEGORIE"].map(CATEGORIES)
    df["DATE"] = pd.to_datetime(df["DATE"])
    df["QUART"] = pd.Categorical(df["QUART"], categories=QUARTS, ordered=True)
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Nettoie les coordonnées géographiques des actes criminels.

    Supprime les coordonnées manquantes ou non positives
    pour éviter de fausser les regroupements géographiques.

    Convertit les coordonnées en kilomètres pour faciliter
    l'interprétation des distances calculées par K-means.

    Args:
        df: DataFrame contenant les actes criminels.

    Returns:
        DataFrame nettoyé avec les coordonnées en kilomètres.
    """

    df = df.dropna(subset=["X", "Y"])
    df = df[(df["X"] > 0) & (df["Y"] > 0)]

    df = df.assign(x_km=df["X"] / 1000, y_km=df["Y"] / 1000)

    return df


def split_data(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split the data into training and testing sets based on the date.

    Args:
        df: DataFrame containing the acts of crime.

    Returns:
        tuple[pd.DataFrame, pd.DataFrame]: The training and testing DataFrames.
    """
    train_df = df[df["DATE"] < DEBUT_TEST]
    test_df = df[df["DATE"] >= DEBUT_TEST]

    return train_df, test_df
