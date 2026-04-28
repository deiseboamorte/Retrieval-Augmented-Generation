import joblib
from src.preprocess import clean_text

model = joblib.load("model.joblib")
vectorizer = joblib.load("vectorizer.joblib")

def predict(text):
    text = clean_text(text)
    X = vectorizer.transform([text])
    return model.predict(X)[0]