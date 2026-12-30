import streamlit as st
import joblib

@st.cache_resource
def load_artifacts():
    return joblib.load("laptop_price_model.joblib"), joblib.load("encoders.joblib")

def apply_style():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
    :root { --violet:#7867f5; --cyan:#45c4d6; }
    html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
    .stApp {
      background:
        radial-gradient(ellipse at 4% 4%, rgba(120,103,245,.20), transparent 31%),
        radial-gradient(ellipse at 94% 18%, rgba(69,196,214,.13), transparent 29%),
        radial-gradient(ellipse at 52% 100%, rgba(120,103,245,.09), transparent 35%),
        var(--background-color);
    }
    [data-testid="stHeader"] { background:rgba(0,0,0,0); }
    [data-testid="stToolbar"] { right:1rem; }
    .block-container { max-width:1240px; padding-top:2.2rem; padding-bottom:4rem; }
    [data-testid="stAppViewContainer"] > .main { background:transparent; }
    [data-testid="stSidebar"] { background:var(--secondary-background-color); }
    [data-testid="stNavigation"] { border-bottom:1px solid rgba(140,130,255,.18); padding-bottom:8px; }
    .eyebrow { color:var(--violet); font-size:11px; font-weight:800; letter-spacing:2.4px; text-transform:uppercase; }
    .hero-title { font-family:Manrope,sans-serif; font-size:clamp(38px,5.2vw,66px); line-height:1.04; letter-spacing:-2.8px; font-weight:800; margin:13px 0 16px; color:var(--text-color); }
    .hero-desc { color:var(--secondary-text-color); font-size:15px; line-height:1.8; max-width:620px; }
    .section-title { font-family:Manrope,sans-serif; font-size:26px; font-weight:800; letter-spacing:-.8px; margin:8px 0 4px; }
    .muted { color:var(--secondary-text-color); font-size:13px; line-height:1.7; }
    .glass-card { padding:22px; border:1px solid rgba(140,130,255,.22); border-radius:20px; background:linear-gradient(145deg,rgba(120,103,245,.10),rgba(120,103,245,.025)); min-height:145px; }
    .glass-card h3 { font-family:Manrope,sans-serif; font-size:18px; margin:5px 0 8px; }
    .metric-number { font-family:Manrope,sans-serif; font-size:30px; font-weight:800; color:var(--violet); }
    .hero-image img { border-radius:24px; border:1px solid rgba(140,130,255,.28); box-shadow:0 24px 70px rgba(0,0,0,.20); }
    div.stButton>button, div[data-testid="stFormSubmitButton"] button {
      min-height:48px; border-radius:13px; font-weight:800; border:0;
      background:linear-gradient(105deg,#6f5cf2,#8c7cf8); color:white;
      box-shadow:0 9px 25px rgba(120,103,245,.25);
    }
    div.stButton>button:hover, div[data-testid="stFormSubmitButton"] button:hover { color:white; filter:brightness(1.08); transform:translateY(-1px); }
    div[data-testid="stTabs"] button { font-weight:700; }
    div[data-testid="stVerticalBlockBorderWrapper"] { border-radius:18px; border-color:rgba(140,130,255,.22); }
    .result-card { padding:25px; border:1px solid rgba(120,103,245,.38); border-radius:20px; background:linear-gradient(120deg,rgba(120,103,245,.18),rgba(69,196,214,.06)); margin-top:18px; }
    .result-price { color:var(--text-color); font-family:Manrope,sans-serif; font-size:clamp(34px,4vw,46px); font-weight:800; margin-top:7px; }
    footer { visibility:hidden; }
    @media(max-width:760px){ .block-container{padding-top:1.2rem;} .hero-title{letter-spacing:-1.5px;} }
    </style>
    """, unsafe_allow_html=True)

def model_or_stop():
    try:
        return load_artifacts()
    except Exception as exc:
        st.error("The prediction model could not be loaded.")
        st.code(str(exc))
        st.info("Check the deployed Python and scikit-learn versions against the model environment.")
        st.stop()
