"""Fixtures partagées : un petit modèle synthétique, pour ne pas dépendre du vrai CSV."""

import importlib

import numpy as np
import pandas as pd
import pytest
from fastapi.testclient import TestClient

from crimezones import model


@pytest.fixture(scope="session")
def model_path(tmp_path_factory):
    """Entraîne un K-means à 3 zones sur 150 points autour de Montréal."""
    rng = np.random.default_rng(0)
    centres = np.array([[280.0, 5036.0], [299.0, 5042.0], [296.0, 5049.0]])
    points = np.vstack([c + rng.normal(0, 1, size=(50, 2)) for c in centres])
    df = pd.DataFrame(points, columns=model.FEATURES)
    chemin = tmp_path_factory.mktemp("modele") / "model.joblib"
    model.save_model(model.train_model(df, k=3), chemin)
    return chemin


@pytest.fixture
def client(model_path, monkeypatch):
    """Client HTTP de test, branché sur le modèle synthétique."""
    monkeypatch.setenv("CRIMEZONES_MODEL", str(model_path))
    from crimezones import api

    importlib.reload(api)  # api charge le modèle à l'import : on le recharge
    return TestClient(api.app)
