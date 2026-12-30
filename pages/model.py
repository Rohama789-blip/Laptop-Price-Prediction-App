import streamlit as st
from common import apply_style

apply_style()
st.markdown('<div class="eyebrow">Behind the estimate</div><div class="hero-title" style="font-size:clamp(34px,4vw,48px)">How the model works.</div><div class="hero-desc">The app turns laptop specifications into encoded model inputs and uses the selected regression model to estimate a price.</div>', unsafe_allow_html=True)

st.markdown('<div class="section-title">Model comparison</div><div class="muted">R² scores recorded in the project README. A higher R² indicates a better fit on the reported evaluation.</div>', unsafe_allow_html=True)
models = [("Linear Regression",0.7418),("Decision Tree",0.7568),("Random Forest",0.8722)]
for name, score in models:
    st.write(f"**{name}** · {score:.4f}")
    st.progress(score)
st.success("Selected model: Random Forest Regressor")

st.markdown('<div class="section-title">Prediction pipeline</div>', unsafe_allow_html=True)
cols = st.columns(4)
steps = [
    ("01","Collect","Choose device, display, processor, graphics, RAM and storage details."),
    ("02","Encode","Saved encoders convert categorical selections into model-compatible values."),
    ("03","Predict","The trained Random Forest model processes the feature row."),
    ("04","Estimate","The app displays the estimated price in euros."),
]
for col,(num,title,desc) in zip(cols,steps):
    with col:
        st.markdown(f'<div class="glass-card"><div class="eyebrow">STEP {num}</div><h3>{title}</h3><div class="muted">{desc}</div></div>',unsafe_allow_html=True)

st.info("The displayed scores are the values documented in this project's README; they are not recalculated during app runtime.")
