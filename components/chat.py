import streamlit as st

def user_message(text):
    st.markdown(
        f"""
        <div class="user-message">
        👤 {text}
        </div>
        """,
        unsafe_allow_html=True
    )

def bot_message(text):
    st.markdown(
        f"""
        <div class="bot-message">
        🤖 {text}
        </div>
        """,
        unsafe_allow_html=True
    )
