import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(layout="wide")

with open("200_mcq_quiz_all_subjects.html", "r", encoding="utf-8") as f:
    html_content = f.read()

# Full-screen style wrapper
st.markdown(
    """
    <style>
    .main .block-container {
        padding-top: 0rem;
        padding-left: 0rem;
        padding-right: 0rem;
        max-width: 100%;
    }
    iframe {
        width: 100% !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

components.html(
    html_content,
    height=2000,   # increase if needed
    width=10000,
    scrolling=True
)