import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("laptop_price_model.joblib")

st.set_page_config(page_title="Laptop Price Prediction", page_icon="💻")

st.title("Laptop Price Prediction")
st.write("Enter laptop details to predict the price.")

company = st.number_input("Company Code", min_value=0)
product = st.number_input("Product Code", min_value=0)
typename = st.number_input("TypeName Code", min_value=0)
inches = st.number_input("Screen Size (Inches)", value=15.6)
ram = st.number_input("RAM (GB)", min_value=2, value=8)
os = st.number_input("OS Code", min_value=0)
weight = st.number_input("Weight (kg)", value=2.0)

screen = st.number_input("Screen Code", min_value=0)
screenw = st.number_input("Screen Width", value=1920)
screenh = st.number_input("Screen Height", value=1080)
touchscreen = st.selectbox("Touchscreen", [0,1])
ips = st.selectbox("IPS Panel", [0,1])
retina = st.selectbox("Retina Display", [0,1])

cpu_company = st.number_input("CPU Company Code", min_value=0)
cpu_freq = st.number_input("CPU Frequency", value=2.5)
cpu_model = st.number_input("CPU Model Code", min_value=0)

primary_storage = st.number_input("Primary Storage (GB)", value=256)
secondary_storage = st.number_input("Secondary Storage (GB)", value=0)

primary_storage_type = st.number_input("Primary Storage Type Code", min_value=0)
secondary_storage_type = st.number_input("Secondary Storage Type Code", min_value=0)

gpu_company = st.number_input("GPU Company Code", min_value=0)
gpu_model = st.number_input("GPU Model Code", min_value=0)

if st.button("Predict Price"):

    data = pd.DataFrame([[

        company,
        product,
        typename,
        inches,
        ram,
        os,
        weight,
        screen,
        screenw,
        screenh,
        touchscreen,
        ips,
        retina,
        cpu_company,
        cpu_freq,
        cpu_model,
        primary_storage,
        secondary_storage,
        primary_storage_type,
        secondary_storage_type,
        gpu_company,
        gpu_model

    ]], columns=[
        "Company",
        "Product",
        "TypeName",
        "Inches",
        "Ram",
        "OS",
        "Weight",
        "Screen",
        "ScreenW",
        "ScreenH",
        "Touchscreen",
        "IPSpanel",
        "RetinaDisplay",
        "CPU_company",
        "CPU_freq",
        "CPU_model",
        "PrimaryStorage",
        "SecondaryStorage",
        "PrimaryStorageType",
        "SecondaryStorageType",
        "GPU_company",
        "GPU_model"
    ])

    prediction = model.predict(data)

    st.success(f"Estimated Laptop Price: € {prediction[0]:.2f}")
