from fastapi import FastAPI
from pydantic import BaseModel
from src.predict import predict

app = FastAPI(
    title="API NLP Jurídico",
    description="Classificação de textos jurídicos",
    version="1.0"
)

class Request(BaseModel):
    text: str

@app.get("/")
def root():
    return {"message": "API está rodando"}

@app.post("/predict")
def classify(req: Request):
    result = predict(req.text)
    return {"classe": result}