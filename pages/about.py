import streamlit as st
from common import apply_style

apply_style()
st.markdown('<div class="eyebrow">Project information</div><div class="hero-title" style="font-size:clamp(34px,4vw,48px)">A machine-learning project with a practical interface.</div><div class="hero-desc">Laptop Price Studio demonstrates how a regression model can turn product specifications into an accessible price estimate.</div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">Technology stack</div>', unsafe_allow_html=True)
cols = st.columns(3)
items = [("Python","Application logic"),("Pandas & NumPy","Data handling"),("Scikit-learn","Regression model"),("Joblib","Saved model artifacts"),("Streamlit","Interactive web app"),("Label encoders","Categorical feature transformation")]
for col,(title,desc) in zip([cols[0],cols[1],cols[2],cols[0],cols[1],cols[2]],items):
    with col:
        st.markdown(f'<div class="glass-card"><h3>{title}</h3><div class="muted">{desc}</div></div>',unsafe_allow_html=True)

st.markdown('<div class="section-title">Project links</div>',unsafe_allow_html=True)
st.markdown("- [GitHub repository](https://github.com/Rohama789-blip/Laptop-Price-Prediction-App)\n- [Dataset source](https://www.kaggle.com/datasets/owm4096/laptop-prices)")
st.caption("This project is an educational machine-learning demonstration. Actual prices vary by region, seller, condition and market demand.")
