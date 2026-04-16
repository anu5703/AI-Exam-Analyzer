import streamlit as st

def init_session():
    defaults = {
        "quiz_started": False,
        "quiz": [],
        "answers": {},
        "submitted": False
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value