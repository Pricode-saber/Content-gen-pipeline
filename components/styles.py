import streamlit as st


def load_css():
    """Load CSS from assets/styles.css file."""
    try:
        with open("assets/styles.css", "r", encoding="utf-8") as f:
            css_content = f.read()
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass
