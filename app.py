import streamlit as st
import numpy as np
import joblib

# Load trained model (no scaler)
model = joblib.load("Rock vs Mine Prediction.joblib")

st.title("🪨 Rock vs 💣 Mine Prediction")
st.write("Copy 60 sonar frequencies from Notepad and paste them below (space or comma separated).")

# Textarea for user input
user_input = st.text_area("Paste 60 frequencies here:")

if st.button("Predict"):
    try:
        # Split input by space or comma
        input_list = user_input.replace(',', ' ').split()
        input_list = [float(x) for x in input_list]

        if len(input_list) != 60:
            st.error("⚠️ Please enter exactly 60 frequencies.")
        else:
            # Convert to numpy
            input_data = np.array(input_list).reshape(1, -1)

            # Make prediction
            prediction = model.predict(input_data)[0]

            # Show result
            if prediction == "R":
                st.success("✅ The object is predicted as: ROCK 🪨")
            else:
                st.error("💣 The object is predicted as: MINE")
    except Exception as e:
        st.error(f"Error: {str(e)}")
