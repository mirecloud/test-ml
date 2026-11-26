import pandas as pd
import pytest

from crimezones import data

ENTETE = "CATEGORIE,DATE,QUART,PDQ,X,Y,LONGITUDE,LATITUDE\n"


def test_load_data_refuse_une_categorie_inconnue(tmp_path):
    csv = tmp_path / "actes.csv"
    csv.write_text(ENTETE + "Fraude,2025-01-01,jour,1,295000,5040000,-73.6,45.5\n")

    with pytest.raises(ValueError, match="Fraude"):
        data.load_data(csv)


def test_clean_data_retire_les_actes_sans_coordonnees():
    df = pd.DataFrame(
        {
            "X": [295000, None, 0],
            "Y": [5040000, 5040000, 5040000],
        }
    )

    resultat = data.clean_data(df)

    assert len(resultat) == 1


def test_clean_data_convertit_en_km():
    df = pd.DataFrame({"X": [295000.0], "Y": [5040000.0]})

    resultat = data.clean_data(df)

    assert resultat["x_km"].iloc[0] == 295.0
    assert resultat["y_km"].iloc[0] == 5040.0


def test_split_data_coupe_au_1er_janvier_2024():
    df = pd.DataFrame({"DATE": pd.to_datetime(["2023-12-31", "2024-01-01"])})

    train, test = data.split_data(df)

    assert train["DATE"].tolist() == [pd.Timestamp("2023-12-31")]
    assert test["DATE"].tolist() == [pd.Timestamp("2024-01-01")]
