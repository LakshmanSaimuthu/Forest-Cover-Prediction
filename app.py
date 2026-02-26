<<<<<<< HEAD
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# =============================
# PAGE CONFIG
# =============================
st.set_page_config(page_title="Forest Cover Prediction", layout="centered")

st.title("🌲 Forest Cover Type Prediction")

# =============================
# LOAD MODEL & SCALER
# =============================
@st.cache_resource
def load_model():
    model = joblib.load("best_forest_cover_model.pkl")
    scaler = joblib.load("scaler.pkl")
    return model, scaler

model, scaler = load_model()

st.success("Model and scaler loaded successfully")

# =============================
# INPUT FEATURES (43 FEATURES)
# =============================
st.subheader("Enter Feature Values")

# Continuous features
Elevation = st.number_input("Elevation", 0.0, 5000.0)
Aspect = st.number_input("Aspect", 0.0, 360.0)
Slope = st.number_input("Slope", 0.0, 60.0)
HD_Hydro = st.number_input("Horizontal Distance to Hydrology", 0.0)
VD_Hydro = st.number_input("Vertical Distance to Hydrology", -500.0, 500.0)
HD_Road = st.number_input("Horizontal Distance to Roadways", 0.0)
Hillshade_9am = st.number_input("Hillshade 9am", 0.0, 255.0)
Hillshade_Noon = st.number_input("Hillshade Noon", 0.0, 255.0)
Hillshade_3pm = st.number_input("Hillshade 3pm", 0.0, 255.0)
HD_Fire = st.number_input("Horizontal Distance to Fire Points", 0.0)

# Wilderness Areas (4)
st.subheader("Wilderness Area")
wilderness = [
    st.checkbox("Wilderness Area 1"),
    st.checkbox("Wilderness Area 2"),
    st.checkbox("Wilderness Area 3"),
    st.checkbox("Wilderness Area 4"),
]

# Soil Types (33 after removal)
st.subheader("Soil Types")
soil_types = []
for i in range(1, 41):
    if i not in [15, 21, 25, 27, 28, 34, 36]:
        soil_types.append(st.checkbox(f"Soil Type {i}"))

# =============================
# PREDICTION
# =============================
if st.button("Predict Cover Type"):

    input_data = [
        Elevation, Aspect, Slope,
        HD_Hydro, VD_Hydro, HD_Road,
        Hillshade_9am, Hillshade_Noon,
        Hillshade_3pm, HD_Fire
    ] + wilderness + soil_types

    X_input = np.array(input_data).reshape(1, -1)

    # SAFETY CHECK
    if X_input.shape[1] != scaler.n_features_in_:
        st.error(
            f"Feature mismatch: expected {scaler.n_features_in_}, got {X_input.shape[1]}"
        )
    else:
        X_scaled = scaler.transform(X_input)
        prediction = model.predict(X_scaled)

        st.success("🌲 Predicted Forest Cover Type")
        st.subheader(f"➡️ {prediction[0]}")

=======
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# =============================
# PAGE CONFIG
# =============================
st.set_page_config(page_title="Forest Cover Prediction", layout="centered")

st.title("🌲 Forest Cover Type Prediction")

# =============================
# LOAD MODEL & SCALER
# =============================
@st.cache_resource
def load_model():
    model = joblib.load("best_forest_cover_model.pkl")
    scaler = joblib.load("scaler.pkl")
    return model, scaler

model, scaler = load_model()

st.success("Model and scaler loaded successfully")

# =============================
# INPUT FEATURES (43 FEATURES)
# =============================
st.subheader("Enter Feature Values")

# Continuous features
Elevation = st.number_input("Elevation", 0.0, 5000.0)
Aspect = st.number_input("Aspect", 0.0, 360.0)
Slope = st.number_input("Slope", 0.0, 60.0)
HD_Hydro = st.number_input("Horizontal Distance to Hydrology", 0.0)
VD_Hydro = st.number_input("Vertical Distance to Hydrology", -500.0, 500.0)
HD_Road = st.number_input("Horizontal Distance to Roadways", 0.0)
Hillshade_9am = st.number_input("Hillshade 9am", 0.0, 255.0)
Hillshade_Noon = st.number_input("Hillshade Noon", 0.0, 255.0)
Hillshade_3pm = st.number_input("Hillshade 3pm", 0.0, 255.0)
HD_Fire = st.number_input("Horizontal Distance to Fire Points", 0.0)

# Wilderness Areas (4)
st.subheader("Wilderness Area")
wilderness = [
    st.checkbox("Wilderness Area 1"),
    st.checkbox("Wilderness Area 2"),
    st.checkbox("Wilderness Area 3"),
    st.checkbox("Wilderness Area 4"),
]

# Soil Types (33 after removal)
st.subheader("Soil Types")
soil_types = []
for i in range(1, 41):
    if i not in [15, 21, 25, 27, 28, 34, 36]:
        soil_types.append(st.checkbox(f"Soil Type {i}"))

# =============================
# PREDICTION
# =============================
if st.button("Predict Cover Type"):

    input_data = [
        Elevation, Aspect, Slope,
        HD_Hydro, VD_Hydro, HD_Road,
        Hillshade_9am, Hillshade_Noon,
        Hillshade_3pm, HD_Fire
    ] + wilderness + soil_types

    X_input = np.array(input_data).reshape(1, -1)

    # SAFETY CHECK
    if X_input.shape[1] != scaler.n_features_in_:
        st.error(
            f"Feature mismatch: expected {scaler.n_features_in_}, got {X_input.shape[1]}"
        )
    else:
        X_scaled = scaler.transform(X_input)
        prediction = model.predict(X_scaled)

        st.success("🌲 Predicted Forest Cover Type")
        st.subheader(f"➡️ {prediction[0]}")

>>>>>>> 5d6e1a6328a604a9762c5bc8e4a83a9f3114dc55
