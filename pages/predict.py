import streamlit as st
import pandas as pd
from common import apply_style, model_or_stop

apply_style()
st.markdown('<div class="eyebrow">Interactive workspace</div><div class="hero-title" style="font-size:clamp(34px,4vw,48px)">Build your laptop profile.</div><div class="hero-desc">Choose the specifications across the four categories, then generate an estimated price.</div>', unsafe_allow_html=True)
model, encoders = model_or_stop()

def encode(col, value):
    return encoders[col].transform([value])[0]

with st.form("laptop_prediction_form"):
    tab_device, tab_display, tab_performance, tab_storage = st.tabs(["① Device", "② Display", "③ Performance", "④ Storage"])
    with tab_device:
        st.markdown("##### Product details")
        c1,c2,c3 = st.columns(3)
        with c1: company = st.selectbox("Brand", list(encoders["Company"].classes_))
        with c2: product = st.selectbox("Product line", list(encoders["Product"].classes_))
        with c3: typename = st.selectbox("Laptop category", list(encoders["TypeName"].classes_))
        c4,c5 = st.columns(2)
        with c4: weight = st.number_input("Weight (kg)", .5, 5.0, 2.0, step=.1)
        with c5: os_name = st.selectbox("Operating system", list(encoders["OS"].classes_))
    with tab_display:
        st.markdown("##### Screen specifications")
        c1,c2,c3 = st.columns(3)
        with c1: inches = st.number_input("Screen size (inches)", 10.0, 20.0, 15.6, step=.1)
        with c2: screenw = st.number_input("Resolution width", 800, 4000, 1920, step=100)
        with c3: screenh = st.number_input("Resolution height", 600, 3000, 1080, step=100)
        c4,c5,c6 = st.columns(3)
        with c4: screen = st.selectbox("Screen technology", list(encoders["Screen"].classes_))
        with c5: touchscreen = st.selectbox("Touchscreen", [0,1], format_func=lambda x: "Yes" if x else "No")
        with c6: ips = st.selectbox("IPS panel", [0,1], format_func=lambda x: "Yes" if x else "No")
        retina = st.selectbox("Retina display", [0,1], format_func=lambda x: "Yes" if x else "No")
    with tab_performance:
        st.markdown("##### Processor and graphics")
        c1,c2 = st.columns(2)
        with c1:
            cpu_company = st.selectbox("Processor brand", list(encoders["CPU_company"].classes_))
            cpu_model = st.selectbox("Processor model", list(encoders["CPU_model"].classes_))
            cpu_freq = st.number_input("CPU frequency (GHz)", .5, 6.0, 2.5, step=.1)
        with c2:
            gpu_company = st.selectbox("Graphics brand", list(encoders["GPU_company"].classes_))
            gpu_model = st.selectbox("Graphics model", list(encoders["GPU_model"].classes_))
            ram = st.selectbox("Memory (RAM)", [2,4,8,16,32,64], index=2, format_func=lambda x: f"{x} GB")
    with tab_storage:
        st.markdown("##### Storage configuration")
        c1,c2 = st.columns(2)
        with c1:
            primary_storage = st.number_input("Primary storage (GB)", 32, 4000, 256, step=128)
            primary_type = st.selectbox("Primary storage type", list(encoders["PrimaryStorageType"].classes_))
        with c2:
            secondary_storage = st.number_input("Secondary storage (GB)", 0, 4000, 0, step=128)
            secondary_type = st.selectbox("Secondary storage type", list(encoders["SecondaryStorageType"].classes_))
    submitted = st.form_submit_button("✨  Estimate laptop price", use_container_width=True)

if submitted:
    input_data = pd.DataFrame([{
        "Company": encode("Company", company), "Product": encode("Product", product),
        "TypeName": encode("TypeName", typename), "Inches": inches, "Ram": ram,
        "OS": encode("OS", os_name), "Weight": weight, "Screen": encode("Screen", screen),
        "ScreenW": screenw, "ScreenH": screenh, "Touchscreen": touchscreen, "IPSpanel": ips,
        "RetinaDisplay": retina, "CPU_company": encode("CPU_company", cpu_company),
        "CPU_freq": cpu_freq, "CPU_model": encode("CPU_model", cpu_model),
        "PrimaryStorage": primary_storage, "SecondaryStorage": secondary_storage,
        "PrimaryStorageType": encode("PrimaryStorageType", primary_type),
        "SecondaryStorageType": encode("SecondaryStorageType", secondary_type),
        "GPU_company": encode("GPU_company", gpu_company), "GPU_model": encode("GPU_model", gpu_model),
    }])
    input_data = input_data[model.feature_names_in_]
    prediction = float(model.predict(input_data)[0])
    st.markdown(f'<div class="result-card"><div class="eyebrow">Your estimated laptop price</div><div class="result-price">€ {prediction:,.2f}</div><div class="muted">Generated from the hardware configuration you selected.</div></div>', unsafe_allow_html=True)
