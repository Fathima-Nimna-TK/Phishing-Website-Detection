
import streamlit as st
import pandas as pd
import joblib
import sys
import sklearn

# Page configuration
st.set_page_config(
    page_title="Phishing Website Detection",
    page_icon="🔐",
    layout="wide"
)

st.write("Python location:", sys.executable)
st.write("Scikit-learn version:", sklearn.__version__)

st.title("🔐 Phishing Website Detection System")

st.write(
    "Enter the encoded website feature values "
    "to predict whether a website is phishing or legitimate."
)

# Display sklearn version
st.write("Scikit-learn version:", sklearn.__version__)

# Load model
try:
    model = joblib.load("phishing_detection_model.pkl")
    features_names = joblib.load("feature_names.pkl")
    scaler = joblib.load("scaler.pkl")
    st.success("Model loaded successfully!")

except Exception as e:
    st.error(f"Model loading error: {e}")
    st.stop()

st.info("Enter values for all 30 features.")

with st.form("phishing_form"):
    st.subheader("Website Features")

    input_data = {}
    columns = st.columns(3)

    for i, feature in enumerate(features_names):
        with columns[i % 3]:
            input_data[feature] = st.selectbox(
                feature,
                options=[-1, 0, 1],
                key=feature
            )

    submitted = st.form_submit_button("Predict Website")

if submitted:
    input_df = pd.DataFrame(
        [input_data],
        columns=features_names
    )

    prediction = model.predict(input_df)[0]
    scaled_data = scaler.transform(input_df)
    scaled_prediction = model.predict(scaled_data)[0]

    st.subheader("Prediction Result")

    if prediction == -1:
        st.error("⚠️ Phishing Website Detected!")
    else:
        st.success("✅ Legitimate Website Detected!")

st.warning(
    'This model provides predictions based on trained dataset patterns.'
    'It may not identify every phishing website correctly.'
)