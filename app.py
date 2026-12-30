from pathlib import Path

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
PAGES_DIR = BASE_DIR / "pages"

st.set_page_config(
    page_title="Laptop Price Studio",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Use absolute paths so Streamlit Cloud resolves page scripts from the
# deployed app directory rather than relying on its current working directory.
pages = [
    st.Page(PAGES_DIR / "home.py", title="Overview", icon="🏠", default=True),
    st.Page(PAGES_DIR / "predict.py", title="Price Predictor", icon="💻"),
    st.Page(PAGES_DIR / "model.py", title="Model Insights", icon="📊"),
    st.Page(PAGES_DIR / "about.py", title="About Project", icon="ℹ️"),
]

navigation = st.navigation(pages, position="top", expanded=False)
navigation.run()
