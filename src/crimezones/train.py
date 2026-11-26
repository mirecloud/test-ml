"""Entraîne le modèle de zones et le sauvegarde.

Usage : python -m crimezones.train <csv> <modele.joblib>
"""

import sys

import numpy as np

from crimezones import data, model


def main() -> None:
    csv_path, model_path = sys.argv[1], sys.argv[2]

    df = data.clean_data(data.load_data(csv_path))
    train, _test = data.split_data(df)

    kmeans = model.train_model(train)
    model.save_model(kmeans, model_path)

    tailles = sorted(np.bincount(kmeans.labels_).tolist(), reverse=True)
    print(f"Modèle sauvegardé : {model_path}")
    print(f"Actes par zone : {tailles}")


if __name__ == "__main__":
    main()
