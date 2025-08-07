import streamlit as st
import joblib
import numpy as np

# Load model and label encoders
@st.cache_resource
def load_model():
    model = joblib.load("disease_outcome_model.joblib")
    le_dict = joblib.load("label_encoders.joblib")
    return model, le_dict

model, le_dict = load_model()

# Features in the expected order
FEATURE_ORDER = [
    'Disease', 'Fever', 'Cough', 'Fatigue', 'Difficulty Breathing',
    'Gender', 'Blood Pressure', 'Cholesterol Level', 'Age'
]

# Simple option lists (replace these with your dataset's unique values if needed)
diseases = le_dict['Disease'].classes_
fever = le_dict['Fever'].classes_
cough = le_dict['Cough'].classes_
fatigue = le_dict['Fatigue'].classes_
breath = le_dict['Difficulty Breathing'].classes_
gender = le_dict['Gender'].classes_
bp = le_dict['Blood Pressure'].classes_
chol = le_dict['Cholesterol Level'].classes_


st.title("Disease Outcome Predictor")

with st.form("patient_form"):
    d = st.selectbox("Disease", diseases)
    f = st.selectbox("Fever", fever)
    c = st.selectbox("Cough", cough)
    fa = st.selectbox("Fatigue", fatigue)
    db = st.selectbox("Difficulty Breathing", breath)
    g = st.selectbox("Gender", gender)
    b = st.selectbox("Blood Pressure", bp)
    ch = st.selectbox("Cholesterol Level", chol)
    a = st.number_input("Age", min_value=0, max_value=120, value=35, step=1)
    submitted = st.form_submit_button("Predict Outcome")

if submitted:
    # Encode inputs
    input_features = [
        le_dict['Disease'].transform([d])[0],
        le_dict['Fever'].transform([f])[0],
        le_dict['Cough'].transform([c])[0],
        le_dict['Fatigue'].transform([fa])[0],
        le_dict['Difficulty Breathing'].transform([db])[0],
        le_dict['Gender'].transform([g])[0],
        le_dict['Blood Pressure'].transform([b])[0],
        le_dict['Cholesterol Level'].transform([ch])[0],
        int(a)
    ]

    arr = np.array(input_features).reshape(1, -1)
    prediction = int(model.predict(arr)[0])
    # Optionally use your class map:
    class_map = {0: "Negative", 1: "Positive"}
    st.success(f"Predicted outcome: **{class_map.get(prediction, prediction)}**")

    # Optionally show explanation or more info here

st.caption("This tool uses a trained ML model to predict patient disease outcome.")
