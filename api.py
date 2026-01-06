from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from predictor import predict_match

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/predict")
def predict(home: str, away: str):
    return predict_match(home, away)
