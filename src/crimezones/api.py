import os

import fastapi
import pandas as pd
from pydantic import BaseModel, Field

from crimezones import model


class Position(BaseModel):
    x: float = Field(ge=260_000, le=320_000, description="X MTM en mètres")
    y: float = Field(ge=5_020_000, le=5_070_000, description="Y MTM en mètres")


app = fastapi.FastAPI()
MODEL_PATH = os.environ.get("CRIMEZONES_MODEL", "artifacts/model.joblib")


@app.get("/")
def read_root():

    return {"Hello": "World"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/zone")
def predict_zone(position: Position):

    valeur_entree = pd.DataFrame(
        {"x_km": [position.x / 1000], "y_km": [position.y / 1000]}
    )

    kmeans = model.load_model(MODEL_PATH)
    zone = kmeans.predict(valeur_entree)[0]
    return {"zone": int(zone)}
