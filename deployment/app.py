import streamlit as st
from churn_pipeline import ChurnPredictor 

predictor = ChurnPredictor()

st.set_page_config(page_title="Churn Prediction", layout="centered")

st.title("Customer Churn Prediction")

st.write("Enter customer details:")



credit_score = st.number_input("Credit Score", 300, 900, 600)
geography = st.selectbox("Geography", ["France", "Germany", "Spain"])
gender = st.selectbox("Gender", ["Male", "Female"])
age = st.number_input("Age", 18, 100, 30)
tenure = st.number_input("Tenure", 0, 10, 3)
balance = st.number_input("Balance", 0.0, 200000.0, 50000.0)
num_products = st.number_input("Number of Products", 1, 4, 1)
has_card = st.selectbox("Has Credit Card", [0, 1])
is_active = st.selectbox("Is Active Member", [0, 1])
salary = st.number_input("Estimated Salary", 0.0, 200000.0, 50000.0)



if st.button("Predict"):
    customer_data = {
        "CreditScore": credit_score,
        "Geography": geography,
        "Gender": gender,
        "Age": age,
        "Tenure": tenure,
        "Balance": balance,
        "NumOfProducts": num_products,
        "HasCrCard": has_card,
        "IsActiveMember": is_active,
        "EstimatedSalary": salary
    }

    pred = predictor.predict(customer_data)

    st.subheader("Result:")

    if pred == 1:
        st.error(f"❌ Customer will churn")
    else:
        st.success(f"✅ Customer will stay")