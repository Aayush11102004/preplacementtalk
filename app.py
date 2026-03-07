import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

# Title
st.title("Diabetes Prediction App")

st.write("Enter patient details to predict diabetes outcome.")

# Input fields
pregnancies = st.number_input("Pregnancies", min_value=0)
glucose = st.number_input("Glucose Level", min_value=0)
bloodpressure = st.number_input("Blood Pressure", min_value=0)
skinthickness = st.number_input("Skin Thickness", min_value=0)
insulin = st.number_input("Insulin", min_value=0)
bmi = st.number_input("BMI", min_value=0.0)
dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0)
age = st.number_input("Age", min_value=0)

# Prediction button
if st.button("Predict"):

    # Create input array
    input_data = np.array([[pregnancies, glucose, bloodpressure,
                            skinthickness, insulin, bmi, dpf, age]])

    # Predict
    prediction = model.predict(input_data)

    # Display result
    if prediction[0] == 1:
        st.error("The person is likely to have Diabetes.")
    else:
        st.success("The person is not likely to have Diabetes.")