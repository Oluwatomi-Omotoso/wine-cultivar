import streamlit as st
import joblib
import pandas as pd
import sklearn

print(sklearn.__version__)

# Load the FULL pipeline (preprocessing + model)
model_pipeline = joblib.load("./models/model.pkl")

st.title("🍷 What cultivar did that wine come from?")
st.write(
    "fill in the details below to find out what wine cultivar class your wine falls under"
)

# Input fields

alcohol_content = st.number_input(
    "Alcoholic content.", min_value=0, max_value=2000, value=0
)
# alcohol_content = st.selectbox("Alcohol content", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

malic_acid = st.number_input("Malic acid", min_value=0, max_value=2000, value=0)
magnesium = st.number_input(
    "What's the magnesium content", min_value=0, max_value=2000, value=0
)
ash = st.number_input("Quantity of ash", min_value=0, max_value=2000, value=0)
malic_acid = st.number_input(
    "What's the malic acid", min_value=0, max_value=2000, value=0
)
alcalinity_of_ash = st.number_input(
    "What's the alcalinity of the ash", min_value=0, max_value=2000, value=0
)
total_phenols = st.number_input(
    "Total Phenol Quantity", min_value=0, max_value=2000, value=0
)
flavanoids = st.number_input(
    "Flavanoids Quantity?", min_value=0, max_value=2000, value=0
)
color_intensity = st.number_input(
    "What's the color intensity", min_value=0, max_value=2000, value=0
)
hue = st.number_input("Hue", min_value=0, max_value=2000, value=0)
od280_od315_of_diluted_wines = st.number_input(
    "od280/od315_of_diluted_wines", min_value=0, max_value=2000, value=0
)
proline = st.number_input("proline", min_value=0, max_value=2000)


if st.button("Predict Wine culticar"):
    # Create DataFrame with correct column names (must match training!)
    input_data = pd.DataFrame(
        {
            "alcohol": [alcohol_content],
            "magnesium": [magnesium],
            "malic_acid": [malic_acid],
            "ash": [ash],
            "alcalinity_of_ash": [alcalinity_of_ash],
            "total_phenols": [total_phenols],
            "flavanoids": [flavanoids],
            "color_intensity": [color_intensity],
            "hue": [hue],
            "od280/od315_of_diluted_wines": [od280_od315_of_diluted_wines],
            "proline": [proline],
        }
    )

    # Predict using the full pipeline (handles encoding + scaling automatically!)
    prediction = model_pipeline.predict(input_data)[0]

    # Survival result
    if prediction == 1:
        st.success(" The cultivar is one....")
    if prediction == 2:
        st.success(" The cultivar is two....")
    if prediction == 3:
        st.success(" The cultivar is three....")
