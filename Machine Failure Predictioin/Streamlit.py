import streamlit as st
import pandas as pd
import pickle

# Load the trained model
model = pickle.load(open("machine_failure_model.sav", "rb"))

# App title
st.title("🛠 Machine Failure Prediction")
st.write("Enter sensor readings to check if the machine will fail or not.")

# User inputs
footfall = st.number_input("Footfall", min_value=0)
temp_mode = st.selectbox("Temperature Mode", [0, 1, 2, 3])
aq = st.number_input("Air Quality (AQ)", min_value=0.0)
uss = st.number_input("USS", min_value=0.0)
cs = st.number_input("CS", min_value=0.0)
voc = st.number_input("VOC", min_value=0.0)
rp = st.number_input("RP", min_value=0.0)
ip = st.number_input("IP", min_value=0.0)
temperature = st.number_input("Temperature", min_value=-50.0, max_value=150.0)

# Prediction
if st.button("🔍 Predict"):
    sample_data = [[footfall, temp_mode, aq, uss, cs, voc, rp, ip, temperature]]
    prediction = model.predict(sample_data)[0]
    
    if prediction == 1:
        st.error("⚠ Machine Failure = 1 (FAIL)")
    else:
        st.success("✅ Machine Failure = 0 (NO FAIL)")

