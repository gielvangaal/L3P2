"""Educatieve Streamlit-demonstratie van het definitief gekozen model."""

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Mushroom ML", page_icon="🍄")
st.title("Mushroom Classifier")
st.warning(
    "Educatieve demonstratie. Dit model is onvoldoende betrouwbaar om "
    "de eetbaarheid van echte paddenstoelen te bepalen. Gebruik de "
    "voorspellingen nooit als eetadvies."
)
st.caption("Model: RF-original_I-02_v1")

# opgeslagen model inladen
model_path = Path(__file__).resolve().parent / "models" / "RF-original_I-02_v1.pkl"

if not model_path.is_file():
    st.error("Modelbestand ontbreekt: models/RF-original_I-02_v1.pkl")
    st.stop()

model = joblib.load(model_path)

# gebruikersinvoer
with st.form("mushroom_features"):
    stem_width = st.number_input("Gemiddelde steeldikte (mm)", min_value=0.1, value=10.0)
    stem_height = st.number_input("Gemiddelde steelhoogte (cm)", min_value=0.1, value=5.0)

    family = st.selectbox(
        "Familie",
        ["Overige familie", "Cortinarius Family", "Bolete Family", "Tricholoma Family"]
    )

    stem_colors = st.multiselect("Steelkleur", ["Geel", "Wit"])
    cap_green = st.checkbox("Hoedkleur bevat groen")

    submitted = st.form_submit_button("Voorspelling uitvoeren")

if submitted:
    # gebruikersinvoer omzetten naar dezelfde acht features als in I-02
    features = {
        "stem-width_avg": stem_width,
        "stem-height_avg": stem_height,
        "family_Cortinarius Family": int(family == "Cortinarius Family"),
        "family_Bolete Family": int(family == "Bolete Family"),
        "stem-color_yellow": int("Geel" in stem_colors),
        "cap-color_green": int(cap_green),
        "stem-color_white": int("Wit" in stem_colors),
        "family_Tricholoma Family": int(family == "Tricholoma Family")
    }

    # dezelfde kolommen en volgorde als tijdens de training gebruiken
    if set(features) != set(model.feature_names_in_):
        st.error("De kenmerken komen niet overeen met het opgeslagen model.")
        st.stop()

    input_df = pd.DataFrame([features], columns=model.feature_names_in_)

    # voorspelling uitvoeren
    prediction = model.predict(input_df)[0]
    probabilities = model.predict_proba(input_df)[0]

    labels = {
        0: "edible",
        1: "poisonous_or_not_recommended"
    }

    st.subheader("Modelresultaat")
    st.write("Voorspelde klasse:", labels[prediction])

    # klassekansen tonen in de volgorde van model.classes_
    for class_id, probability in zip(model.classes_, probabilities):
        st.write(f"{labels[class_id]}: {probability:.1%}")

    st.caption(
        "Dit zijn modeluitkomsten, geen betrouwbare kansen op daadwerkelijke "
        "eetbaarheid."
    )
