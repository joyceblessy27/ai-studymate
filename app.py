import streamlit as st
from src.extract import extract_pages

st.title("AI StudyMate")
uploaded = st.file_uploader("Upload your study PDF", type="pdf")

if uploaded:
    pages = extract_pages(uploaded.read(), uploaded.name)
    st.success(f"{uploaded.name}: {len(pages)} pages extracted")
    for p in pages:
        with st.expander(f"Page {p['page']}"):
            st.text(p["text"] or "(no text on this page)")