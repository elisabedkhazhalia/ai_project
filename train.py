import mlflow
import mlflow.sklearn
from sklearn.linear_model import LinearRegression
import numpy as np

# 1. ექსპერიმენტის შექმნა
mlflow.set_experiment("Car_Price_Prediction")

# მონაცემები: [წელი, გარბენი, ძრავის მოცულობა]
X = [[2015, 120000, 2.0], [2018, 50000, 2.5], [2020, 20000, 2.0], [2022, 5000, 3.0]]
# ფასები (Labels) - USD-ში
y = [8500, 15000, 20000, 28000]

with mlflow.start_run():
    # მოდელის შექმნა და წვრთნა
    model = LinearRegression()
    model.fit(X, y)

    # პარამეტრების შენახვა
    mlflow.log_param("algorithm", "Linear Regression")

    # მეტრიკის შენახვა (Accuracy/Score)
    score = model.score(X, y)
    mlflow.log_metric("model_score", score)

    # მოდელის ლოგირება (შენახვა)
    mlflow.sklearn.log_model(model, "car_model")

    print(f"წარმატებით დასრულდა! მოდელის სიზუსტეა: {score:.4f}")

    