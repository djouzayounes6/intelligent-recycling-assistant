"""Streamlit recycling assistant demo."""
import streamlit as st
from PIL import Image

from src.classifier import WasteClassifier
from src.suggestions import suggest

st.title("Intelligent Recycling Assistant")
st.caption("Upload a photo to learn how to sort it")
uploaded = st.file_uploader("Waste image", type=["jpg", "jpeg", "png"])
if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, width=300)
    category, confidence = WasteClassifier().predict(image)
    st.subheader(f"{category} ({confidence:.0%})")
    st.info(suggest(category, confidence))
