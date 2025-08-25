import streamlit as st
import pickle
import numpy as np

# Load trained model
with open("cold_drink_model.sav", "rb") as f:
    model = pickle.load(f)

# Title
st.title("🥤 Cold Drink Sales Predictor")

st.write("Enter the temperature (°C) to predict cold drink sales in the supermarket.")

# Input: Temperature
temperature = st.number_input("Temperature (°C):", min_value=-10, max_value=50, value=30)

# Convert input into correct shape for model
features = np.array([[temperature]])

# Prediction button
if st.button("Predict Sales"):
    prediction = model.predict(features)
    st.success(f"✅ Estimated Cold Drink Sales: {prediction[0]:,.0f} units")
