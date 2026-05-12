from churn_pipeline import ChurnPredictor

predictor = ChurnPredictor()

sample_customer = {
    "CreditScore": 600,
    "Geography": "France",
    "Gender": "Male",
    "Age": 40,
    "Tenure": 5,
    "Balance": 60000,
    "NumOfProducts": 2,
    "HasCrCard": 1,
    "IsActiveMember": 1,
    "EstimatedSalary": 50000
}

pred = predictor.predict(sample_customer)

print(pred)