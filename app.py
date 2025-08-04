import streamlit as st
import pandas as pd
import joblib

# Charger le modèle et le scaler

with open("logistic_churn_model.pkl", "rb") as f:
    model = joblib.load(f)
    scaler = joblib.load("scaler.pkl")


# Configuration de la page
st.set_page_config(page_title="Prédiction de Churn Expresso", layout="centered")

# Personnalisation du style via CSS
st.markdown(
    """
    <style>
        body {
            background-color: #0c1f3c;
            color: white;
        }
        .stApp {
            background-color: #0c1f3c;
        }
        h1, h2, h3, h4, h5, h6, p, label, .stMarkdown {
            color: #ffffff !important;
        }
        .css-1cpxqw2, .css-1d391kg {
            background-color: #12345b !important;
            color: white !important;
        }
        .stButton button {
            background-color: #1a4d8f;
            color: white;
        }
        .stNumberInput input {
            background-color: #1c2c4c;
            color: white;
        }
        .stSelectbox div[role="combobox"] {
            background-color: #1c2c4c;
            color: white;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("📉 Prédiction du Churn Client - Expresso")
st.markdown("**Entrez les informations du client :**")

# Champs utilisateur
REGION = st.selectbox("Région", [1, 2, 3, 4, 5, 6, 7])
TENURE = st.number_input("Ancienneté (mois)", min_value=0)
MONTANT = st.number_input("Montant", min_value=0.0)
FREQUENCE_RECH = st.number_input("Fréquence de recharge", min_value=0.0)
REVENUE = st.number_input("Revenu", min_value=0.0)
ARPU_SEGMENT = st.number_input("ARPU Segment", min_value=0.0)
FREQUENCE = st.number_input("Fréquence", min_value=0.0)
DATA_VOLUME = st.number_input("Volume de données", min_value=0.0)
ON_NET = st.number_input("Minutes ON_NET", min_value=0.0)
ORANGE = st.number_input("Minutes vers ORANGE", min_value=0.0)
TIGO = st.number_input("Minutes vers TIGO", min_value=0.0)
ZONE1 = st.number_input("Minutes ZONE1", min_value=0.0)
ZONE2 = st.number_input("Minutes ZONE2", min_value=0.0)
MRG = st.number_input("Montant moyen rechargé", min_value=0.0)
REGULARITY = st.number_input("Régularité", min_value=0.0)
TOP_PACK = st.selectbox("Top Pack", [0, 1, 2, 3])
FREQ_TOP_PACK = st.number_input("Fréquence du Top Pack", min_value=0.0)

# DataFrame avec les données utilisateur
client_data = pd.DataFrame([[
    REGION, TENURE, MONTANT, FREQUENCE_RECH, REVENUE, ARPU_SEGMENT,
    FREQUENCE, DATA_VOLUME, ON_NET, ORANGE, TIGO, ZONE1, ZONE2,
    MRG, REGULARITY, TOP_PACK, FREQ_TOP_PACK
]], columns=[
    'REGION', 'TENURE', 'MONTANT', 'FREQUENCE_RECH', 'REVENUE', 'ARPU_SEGMENT',
    'FREQUENCE', 'DATA_VOLUME', 'ON_NET', 'ORANGE', 'TIGO', 'ZONE1', 'ZONE2',
    'MRG', 'REGULARITY', 'TOP_PACK', 'FREQ_TOP_PACK'
])

# Mise à l'échelle
try:
    client_data_scaled = scaler.transform(client_data)

    if st.button("🔍 Prédire"):
        prediction = model.predict(client_data_scaled)[0]

        if prediction == 1:
            st.error("❌ Ce client est à risque de **churn**.")
        else:
            st.success("✅ Ce client **n’est pas** à risque de churn.")
except Exception as e:
    st.error(f"Erreur lors de la prédiction : {e}")
