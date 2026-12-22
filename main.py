from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import joblib

app = FastAPI(title="EstateIQ - Property Intelligence")

# Load trained ML model
model = joblib.load("model.pkl")


class Property(BaseModel):
    area: float
    bedrooms: int
    bathrooms: int
    age: int


@app.get("/api")
def home():
    return {"message": "Welcome to EstateIQ"}


@app.post("/predict")
def predict_price(property: Property):

    features = [[
        property.area,
        property.bedrooms,
        property.bathrooms,
        property.age
    ]]

    prediction = model.predict(features)[0]

    return {
        "predicted_price": round(float(prediction), 2),
        "currency": "INR lakh"
    }


# Serve frontend files
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")