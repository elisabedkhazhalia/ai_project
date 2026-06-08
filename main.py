from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
from sklearn.linear_model import LinearRegression

app = FastAPI(title="Used Car Price Prediction API")

# მოდელის მომზადება
model = LinearRegression()
# [წელი, გარბენი, ძრავის მოცულობა]
X_train = [[2015, 120000, 2.0], [2018, 50000, 2.5], [2020, 20000, 2.0], [2022, 5000, 3.0]]
# ფასები USD-ში
y_train = [8500, 15000, 20000, 28000]

model.fit(X_train, y_train)


class CarData(BaseModel):
    year: int
    mileage: int
    engine_size: float


@app.get("/")
def home():
    return {"message": "Used Car Price Prediction API is Running!"}


@app.post("/predict")
def predict(data: CarData):
    # მონაცემების მომზადება პროგნოზისთვის
    features = np.array([[data.year, data.mileage, data.engine_size]])
    prediction = model.predict(features)
    return {"predicted_price": round(float(prediction[0]), 2)}