import streamlit as st
import pandas as pd

st.header("🔍 Early Disease Risk Prediction")

# Input fields
age = st.number_input("Age", 1, 100, 25)
bmi = st.slider("Your BMI", 10.0, 50.0, 22.0)
sugar = st.number_input("Blood Sugar Level", 50, 300, 90)

if st.button("Calculate My Risk"):
    # Yahan hum baad mein model.pkl load karenge
    risk = (bmi * 0.5) + (sugar * 0.2)
    if risk > 30:
        st.error(f"High Risk Detected ({risk:.1f}%). Please consult a specialist.")
    else:
        st.success("You are doing great! Low risk detected.")