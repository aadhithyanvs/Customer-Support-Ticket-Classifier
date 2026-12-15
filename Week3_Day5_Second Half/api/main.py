from contextlib import asynccontextmanager
from pathlib import Path
from typing import List

import joblib
from fastapi import FastAPI, Request
from pydantic import BaseModel, Field, field_validator

BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR.parent.parent / "Week3_Day5_First_Half" / "models"
CATEGORY_MODEL_PATH = MODELS_DIR / "category_model.pkl"
PRIORITY_MODEL_PATH = MODELS_DIR / "priority_model.pkl"


class TicketRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Customer support ticket text")

    @field_validator("text")
    @classmethod
    def text_must_not_be_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Ticket text must not be empty or whitespace")
        return value


class BatchTicketRequest(BaseModel):
    tickets: List[TicketRequest] = Field(..., min_length=1)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load both models once when the API starts, not on every request.
    app.state.category_model = joblib.load(CATEGORY_MODEL_PATH)
    app.state.priority_model = joblib.load(PRIORITY_MODEL_PATH)
    yield


app = FastAPI(title="Customer Support Ticket Classifier", version="1.0.0", lifespan=lifespan)


def make_prediction(text: str, category_model, priority_model) -> dict:
    category = str(category_model.predict([text])[0])
    priority = str(priority_model.predict([text])[0])
    category_probabilities = category_model.predict_proba([text])[0]
    priority_probabilities = priority_model.predict_proba([text])[0]
    confidence = (float(max(category_probabilities)) + float(max(priority_probabilities))) / 2
    return {
        "category": category.title(),
        "priority": priority.title(),
        "confidence": round(confidence, 2)
    }


@app.get("/health")
def health(request: Request):
    return {
        "status": "healthy",
        "models_loaded": hasattr(request.app.state, "category_model") and hasattr(request.app.state, "priority_model")
    }


@app.post("/predict")
def predict(payload: TicketRequest, request: Request):
    return make_prediction(payload.text, request.app.state.category_model, request.app.state.priority_model)


@app.post("/predict-batch")
def predict_batch(payload: BatchTicketRequest, request: Request):
    return {
        "predictions": [
            make_prediction(ticket.text, request.app.state.category_model, request.app.state.priority_model)
            for ticket in payload.tickets
        ]
    }
