import os

import fastapi
import pandas as pd
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from pydantic import BaseModel, Field

from crimezones import model

resource = Resource.create({"service.name": "crimezones-api"})
provider = TracerProvider(resource=resource)
provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter()))
trace.set_tracer_provider(provider)


class Position(BaseModel):
    x: float = Field(ge=260_000, le=320_000, description="X MTM en mètres")
    y: float = Field(ge=5_020_000, le=5_070_000, description="Y MTM en mètres")


app = fastapi.FastAPI()
MODEL_PATH = os.environ.get("CRIMEZONES_MODEL", "artifacts/model.joblib")
kmeans = model.load_model(MODEL_PATH)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/zone")
def predict_zone(position: Position):

    valeur_entree = pd.DataFrame(
        {"x_km": [position.x / 1000], "y_km": [position.y / 1000]}
    )

    zone = kmeans.predict(valeur_entree)[0]
    return {"zone": int(zone)}


FastAPIInstrumentor.instrument_app(app)
