import streamlit as st
import pandas as pd
import joblib
import numpy as np

scaler = joblib.load("scaler.pkl")
model = joblib.load("model.pkl")


st.title("Customer Churn Prediction App")

st.divider()

st.write("Please enter the values and hit the predict button for getting a prediction.")

st.divider()

age = st.number_input("Enter Age", min_value= 10, max_value= 100, value= 30)

gender = st.selectbox("Enter the Gender",["Male", "Female"])

tenure = st.number_input("Enter Tenure", min_value= 0, max_value= 130, value= 10)

monthlycharge = st.number_input("Enter Monthly Charge", min_value= 30, max_value= 150)

st.divider()

predictbutton = st.button("Predict!")

st.divider()

if predictbutton:
    gender_selection = 1 if gender == "Female" else 0

    x = [age, gender_selection, tenure, monthlycharge]
    x1 = np.array(x)
    x_array = scaler.transform([x1])
    prediction = model.predict(x_array)[0]
    predicted = "Yes" if prediction == 1 else "No"

    st.write(f"Predicted: {predicted}")
else:
    st.write("Please enter the values and use predict button")