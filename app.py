import streamlit as st

st.set_page_config(
    page_title="Laptop Price Studio",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

pages = [
    st.Page("pages/home.py", title="Overview", icon="🏠", default=True),
    st.Page("pages/predict.py", title="Price Predictor", icon="💻"),
    st.Page("pages/model.py", title="Model Insights", icon="📊"),
    st.Page("pages/about.py", title="About Project", icon="✦"),
]

navigation = st.navigation(pages, position="top", expanded=False)
navigation.run()
