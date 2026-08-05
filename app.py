import streamlit as st
import pandas as pd
import joblib

# Load model and encoders
model = joblib.load("laptop_price_model.joblib")
encoders = joblib.load("encoders.joblib")

st.set_page_config(page_title="Laptop Price Predictor", page_icon="💻")

st.title("Laptop Price Prediction")
st.write("Enter laptop specifications below and click Predict.")

# Helper function
def encode(col, value):
    return encoders[col].transform([value])[0]

# User Inputs
company = st.selectbox("Company", list(encoders["Company"].classes_))
product = st.selectbox("Product", list(encoders["Product"].classes_))
typename = st.selectbox("Type", list(encoders["TypeName"].classes_))

inches = st.number_input("Screen Size (Inches)", 10.0, 20.0, 15.6)

ram = st.selectbox("RAM (GB)", [2, 4, 8, 16, 32, 64])

os = st.selectbox("Operating System", list(encoders["OS"].classes_))

weight = st.number_input("Weight (kg)", 0.5, 5.0, 2.0)

screen = st.selectbox("Screen Type", list(encoders["Screen"].classes_))
screenw = st.number_input("Screen Width", 800, 4000, 1920)
screenh = st.number_input("Screen Height", 600, 3000, 1080)

touchscreen = st.selectbox("Touchscreen", [0, 1])

ips = st.selectbox("IPS Panel", [0, 1])

retina = st.selectbox("Retina Display", [0, 1])

cpu_company = st.selectbox("CPU Company", list(encoders["CPU_company"].classes_))
cpu_freq = st.number_input("CPU Frequency (GHz)", 0.5, 6.0, 2.5)
cpu_model = st.selectbox("CPU Model", list(encoders["CPU_model"].classes_))

primary_storage = st.number_input("Primary Storage (GB)", 32, 4000, 256)
secondary_storage = st.number_input("Secondary Storage (GB)", 0, 4000, 0)

primary_type = st.selectbox("Primary Storage Type", list(encoders["PrimaryStorageType"].classes_))
secondary_type = st.selectbox("Secondary Storage Type", list(encoders["SecondaryStorageType"].classes_))

gpu_company = st.selectbox("GPU Company", list(encoders["GPU_company"].classes_))
gpu_model = st.selectbox("GPU Model", list(encoders["GPU_model"].classes_))

# Prediction
if st.button("Predict Price"):

    input_data = pd.DataFrame([{
        "Company": encode("Company", company),
        "Product": encode("Product", product),
        "TypeName": encode("TypeName", typename),
        "Inches": inches,
        "Ram": ram,
        "OS": encode("OS", os),
        "Weight": weight,
        "Screen": encode("Screen", screen),
        "ScreenW": screenw,
        "ScreenH": screenh,
        "Touchscreen": touchscreen,
        "IPSpanel": ips,
        "RetinaDisplay": retina,
        "CPU_company": encode("CPU_company", cpu_company),
        "CPU_freq": cpu_freq,
        "CPU_model": encode("CPU_model", cpu_model),
        "PrimaryStorage": primary_storage,
        "SecondaryStorage": secondary_storage,
        "PrimaryStorageType": encode("PrimaryStorageType", primary_type),
        "SecondaryStorageType": encode("SecondaryStorageType", secondary_type),
        "GPU_company": encode("GPU_company", gpu_company),
        "GPU_model": encode("GPU_model", gpu_model)
    }])

    st.write(input_data.columns.tolist())
    st.write(list(model.feature_names_in_))

    input_data = input_data[model.feature_names_in_]

    prediction = model.predict(input_data)[0]

    st.success(f"Estimated Laptop Price: € {prediction:.2f}")
