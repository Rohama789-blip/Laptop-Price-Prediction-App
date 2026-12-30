import streamlit as st
from common import apply_style

apply_style()
left, right = st.columns([1.08, .92], gap="large", vertical_alignment="center")
with left:
    st.markdown("""
    <div class="eyebrow">Laptop Price Studio · Machine learning</div>
    <div class="hero-title">Know what your laptop is worth.</div>
    <div class="hero-desc">A smarter way to estimate laptop prices. Explore how hardware, performance and display specifications influence an estimated value — powered by a trained machine-learning model.</div>
    """, unsafe_allow_html=True)
    st.write("")
    if st.button("Start price prediction  →", use_container_width=True):
        st.switch_page("pages/predict.py")
    st.caption("A quick estimate based on the specifications you provide.")
with right:
    st.markdown('<div class="hero-image">', unsafe_allow_html=True)
    st.image("https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=1400&q=90", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

st.write("")
st.markdown('<div class="section-title">Your laptop, broken down</div><div class="muted">Explore the key specification groups used by the prediction workflow.</div>', unsafe_allow_html=True)
cols = st.columns(3, gap="medium")
cards = [
    ("01 · Device", "Brand, product family, laptop category and operating system."),
    ("02 · Display", "Screen size, resolution, panel technology and touch support."),
    ("03 · Performance", "Processor, graphics hardware, memory and storage configuration."),
]
for col, (heading, body) in zip(cols, cards):
    with col:
        st.markdown(f'<div class="glass-card"><div class="eyebrow">{heading}</div><h3>Specifications</h3><div class="muted">{body}</div></div>', unsafe_allow_html=True)

st.write("")
st.markdown('<div class="section-title">Built for quick exploration</div>', unsafe_allow_html=True)
a,b,c = st.columns(3)
for col, value, label in [(a,"22","input features"),(b,"3","regression models compared"),(c,"1","best-performing model selected")]:
    with col:
        st.markdown(f'<div class="glass-card"><div class="metric-number">{value}</div><div class="muted">{label}</div></div>', unsafe_allow_html=True)
st.caption("Predictions are indicative estimates, not live marketplace quotes.")
