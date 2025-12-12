import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/predict"   # FastAPI URL

st.set_page_config(page_title="Insurance Premium Predictor", layout="wide")

st.title("💡 Insurance Premium Category Prediction")
st.write("Provide user details to predict the insurance premium risk category.")

# Form UI
with st.form("prediction_form"):
    st.subheader("User Details")

    age = st.number_input("Age", min_value=1, max_value=120, value=30)
    weight = st.number_input("Weight (kg)", min_value=1.0, max_value=200.0, value=70.0)
    height = st.number_input("Height (meters)", min_value=0.5, max_value=2.5, value=1.7)
    income_lpa = st.number_input("Annual Income (LPA)", min_value=1.0, value=10.0)

    smoker = st.selectbox("Are you a smoker?", ["yes", "no"])

    city = st.text_input("City", value="Mumbai")

    occupation = st.selectbox(
        "Occupation",
        [
            'retired', 'freelancer', 'student', 'government_job',
            'business_owner', 'unemployed', 'private_job'
        ]
    )

    submit_button = st.form_submit_button("Predict")

if submit_button:
    with st.spinner("Making prediction..."):

        payload = {
            "age": age,
            "weight": weight,
            "height": height,
            "income_lpa": income_lpa,
            "smoker": smoker,
            "city": city,
            "occupation": occupation
        }

        try:
            response = requests.post(API_URL, json=payload)

            if response.status_code == 200:
                response_json = response.json()   # FIX HERE

                st.success("Prediction Received!")

                st.subheader("Prediction Result")
                st.write(f"###  Predicted Category: **{response_json['predicted_category']}**")
                st.write(f"###  Confidence: **{response_json['confidence']}**")

                st.subheader("Class Probabilities")
                st.json(response_json["class_probabilities"])

            else:
                st.error(f"API Error: {response.text}")

        except Exception as e:
            st.error(f"Error connecting to API: {str(e)}")


