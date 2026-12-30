import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Laptop Price Studio",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Load the trained model and encoders.
@st.cache_resource
def load_artifacts():
    model = joblib.load("laptop_price_model.joblib")
    encoders = joblib.load("encoders.joblib")
    return model, encoders

try:
    model, encoders = load_artifacts()
except Exception as exc:
    st.error("The prediction model could not be loaded.")
    st.code(str(exc))
    st.info("Please check the model's scikit-learn version and the deployed Python environment.")
    st.stop()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root { --accent:#7667f5; --accent2:#a69cff; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp {
  background:
    radial-gradient(ellipse at 8% 0%, rgba(118,103,245,.13), transparent 34%),
    radial-gradient(ellipse at 96% 28%, rgba(69,170,190,.08), transparent 30%),
    var(--background-color);
}
.block-container { max-width:1240px; padding-top:1.6rem; padding-bottom:3.5rem; }
.hero-copy { padding:22px 8px 18px 0; }
.eyebrow { color:var(--accent2); font-size:11px; font-weight:800; letter-spacing:2.5px; text-transform:uppercase; }
.hero-title { font-family:Manrope,sans-serif; font-size:clamp(34px,4.5vw,56px); line-height:1.08; letter-spacing:-2px; font-weight:800; margin:12px 0 14px; color:var(--text-color); }
.hero-desc { color:var(--secondary-text-color); font-size:15px; line-height:1.75; max-width:550px; }
.hero-pills { display:flex; flex-wrap:wrap; gap:8px; margin-top:22px; }
.hero-pill { border:1px solid rgba(145,135,255,.28); background:rgba(118,103,245,.09); border-radius:999px; padding:7px 12px; font-size:11px; font-weight:700; color:var(--text-color); }
.hero-image img { width:100%; height:300px; object-fit:cover; border-radius:22px; border:1px solid rgba(145,135,255,.25); box-shadow:0 18px 55px rgba(0,0,0,.16); }
.section-heading { font-family:Manrope,sans-serif; font-size:23px; font-weight:800; letter-spacing:-.6px; margin:10px 0 3px; }
.section-sub { color:var(--secondary-text-color); font-size:13px; margin-bottom:18px; }
div[data-testid="stVerticalBlockBorderWrapper"] { border-radius:17px; border-color:rgba(145,135,255,.20); }
div[data-testid="stTabs"] button { font-weight:700; }
div[data-testid="stSelectbox"], div[data-testid="stNumberInput"] { padding-bottom:7px; }
div.stButton>button, div[data-testid="stFormSubmitButton"] button {
  min-height:48px; border-radius:12px; font-weight:800; border:0;
  background:linear-gradient(100deg,#6e5cf4,#8b7cf8); color:white;
  box-shadow:0 8px 22px rgba(118,103,245,.22);
}
div.stButton>button:hover, div[data-testid="stFormSubmitButton"] button:hover {
  border:0; color:white; filter:brightness(1.08); transform:translateY(-1px);
}
.result-card { padding:22px 24px; border:1px solid rgba(118,103,245,.35); border-radius:18px; background:linear-gradient(120deg,rgba(118,103,245,.16),rgba(118,103,245,.04)); margin-top:18px; }
.result-label { color:var(--secondary-text-color); font-size:11px; letter-spacing:1.8px; font-weight:800; text-transform:uppercase; }
.result-price { color:var(--text-color); font-family:Manrope,sans-serif; font-size:clamp(30px,4vw,42px); font-weight:800; margin-top:7px; }
div[data-testid="stAlert"] { border-radius:14px; }
footer { visibility:hidden; }
@media (max-width: 760px) {
  .hero-image img { height:210px; }
  .hero-copy { padding-top:4px; }
  .block-container { padding-top:1rem; }
}
</style>
""", unsafe_allow_html=True)

# Hero section: editorial copy beside a laptop photograph.
hero_left, hero_right = st.columns([1.08, 0.92], gap="large", vertical_alignment="center")
with hero_left:
    st.markdown("""
    <div class="hero-copy">
      <div class="eyebrow">Smart pricing · Machine learning</div>
      <div class="hero-title">Find the right value for your next laptop.</div>
      <div class="hero-desc">Explore an estimated market price from your laptop's hardware and configuration. Choose the specifications and get an instant prediction from our trained Random Forest model.</div>
      <div class="hero-pills">
        <span class="hero-pill">✦ ML-powered estimate</span>
        <span class="hero-pill">⚡ Instant result</span>
        <span class="hero-pill">⌘ 22 product features</span>
      </div>
    </div>
    """, unsafe_allow_html=True)
with hero_right:
    st.markdown('<div class="hero-image">', unsafe_allow_html=True)
    st.image(
        "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=1200&q=85",
        use_container_width=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()
st.markdown('<div class="section-heading">Configure your laptop</div>', unsafe_allow_html=True)
st.markdown('<div class="section-sub">Fill in the details below. You can move between categories without losing your selections.</div>', unsafe_allow_html=True)

def encode(col, value):
    return encoders[col].transform([value])[0]

with st.form("laptop_prediction_form"):
    tab_device, tab_display, tab_performance, tab_storage = st.tabs([
        "① Device", "② Display", "③ Performance", "④ Storage"
    ])

    with tab_device:
        st.markdown("##### Product details")
        c1, c2, c3 = st.columns(3)
        with c1:
            company = st.selectbox("Brand", list(encoders["Company"].classes_))
        with c2:
            product = st.selectbox("Product line", list(encoders["Product"].classes_))
        with c3:
            typename = st.selectbox("Laptop category", list(encoders["TypeName"].classes_))
        c4, c5 = st.columns(2)
        with c4:
            weight = st.number_input("Weight (kg)", 0.5, 5.0, 2.0, step=0.1)
        with c5:
            os_name = st.selectbox("Operating system", list(encoders["OS"].classes_))

    with tab_display:
        st.markdown("##### Screen specifications")
        c1, c2, c3 = st.columns(3)
        with c1:
            inches = st.number_input("Screen size (inches)", 10.0, 20.0, 15.6, step=0.1)
        with c2:
            screenw = st.number_input("Resolution width", 800, 4000, 1920, step=100)
        with c3:
            screenh = st.number_input("Resolution height", 600, 3000, 1080, step=100)
        c4, c5, c6 = st.columns(3)
        with c4:
            screen = st.selectbox("Screen technology", list(encoders["Screen"].classes_))
        with c5:
            touchscreen = st.selectbox("Touchscreen", [0, 1], format_func=lambda x: "Yes" if x else "No")
        with c6:
            ips = st.selectbox("IPS panel", [0, 1], format_func=lambda x: "Yes" if x else "No")
        retina = st.selectbox("Retina display", [0, 1], format_func=lambda x: "Yes" if x else "No")

    with tab_performance:
        st.markdown("##### Processor and graphics")
        c1, c2 = st.columns(2)
        with c1:
            cpu_company = st.selectbox("Processor brand", list(encoders["CPU_company"].classes_))
            cpu_model = st.selectbox("Processor model", list(encoders["CPU_model"].classes_))
            cpu_freq = st.number_input("CPU frequency (GHz)", 0.5, 6.0, 2.5, step=0.1)
        with c2:
            gpu_company = st.selectbox("Graphics brand", list(encoders["GPU_company"].classes_))
            gpu_model = st.selectbox("Graphics model", list(encoders["GPU_model"].classes_))
            ram = st.selectbox("Memory (RAM)", [2, 4, 8, 16, 32, 64], index=2, format_func=lambda x: f"{x} GB")

    with tab_storage:
        st.markdown("##### Storage configuration")
        c1, c2 = st.columns(2)
        with c1:
            primary_storage = st.number_input("Primary storage (GB)", 32, 4000, 256, step=128)
            primary_type = st.selectbox("Primary storage type", list(encoders["PrimaryStorageType"].classes_))
        with c2:
            secondary_storage = st.number_input("Secondary storage (GB)", 0, 4000, 0, step=128)
            secondary_type = st.selectbox("Secondary storage type", list(encoders["SecondaryStorageType"].classes_))

    st.markdown("---")
    submitted = st.form_submit_button("✨  Estimate laptop price", use_container_width=True)

if submitted:
    input_data = pd.DataFrame([{
        "Company": encode("Company", company),
        "Product": encode("Product", product),
        "TypeName": encode("TypeName", typename),
        "Inches": inches,
        "Ram": ram,
        "OS": encode("OS", os_name),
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
        "GPU_model": encode("GPU_model", gpu_model),
    }])
    input_data = input_data[model.feature_names_in_]
    prediction = float(model.predict(input_data)[0])
    st.markdown(f"""
    <div class="result-card">
      <div class="result-label">Your estimated laptop price</div>
      <div class="result-price">€ {prediction:,.2f}</div>
      <div style="color:var(--secondary-text-color);font-size:12px;margin-top:6px">Prediction generated from the selected hardware configuration.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.caption("Laptop Price Studio · Machine-learning estimate · Prices are indicative and may differ from actual market listings.")
