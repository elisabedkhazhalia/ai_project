# Used Car Price Prediction API 🚗

Machine Learning პროექტი, რომელიც წინასწარმეტყველებს მანქანის ფასს წელის, გარბენის და ძრავის მოცულობის მიხედვით.

## ტექნოლოგიები

- **Python** — პროგრამირების ენა
- **scikit-learn** — Linear Regression მოდელი
- **MLflow** — მოდელის ექსპერიმენტების თვალყურის დევნება
- **FastAPI** — REST API სერვისი

## პროექტის სტრუქტურა

```
ai_project/
├── main.py          # FastAPI სერვისი
├── train.py         # MLflow + მოდელის წვრთნა
├── requirements.txt # დამოკიდებულებები
└── README.md        # დოკუმენტაცია
```

## გაშვების ინსტრუქცია

### 1. დამოკიდებულებების ინსტალაცია

```bash
python -m pip install -r requirements.txt
```

### 2. მოდელის წვრთნა (MLflow)

```bash
python train.py
```

MLflow UI-ის სანახავად:
```bash
mlflow ui
```
შემდეგ გახსენი: `http://127.0.0.1:5000`

### 3. FastAPI სერვისის გაშვება

```bash
python -m uvicorn main:app --reload
```

Swagger UI: `http://127.0.0.1:8000/docs`

## API გამოყენება

### POST /predict

**Request:**
```json
{
  "year": 2019,
  "mileage": 35000,
  "engine_size": 2.0
}
```

**Response:**
```json
{
  "predicted_price": 17241.41
}
```

## მონაცემები

| წელი | გარბენი | ძრავი | ფასი ($) |
|------|---------|-------|----------|
| 2015 | 120,000 | 2.0   | 8,500    |
| 2018 | 50,000  | 2.5   | 15,000   |
| 2020 | 20,000  | 2.0   | 20,000   |
| 2022 | 5,000   | 3.0   | 28,000   |