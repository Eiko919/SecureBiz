from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SecureBiz",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove o cromo do Streamlit para o site ocupar a tela inteira.
st.markdown(
    """
    <style>
      #MainMenu, header[data-testid="stHeader"], footer {display:none !important;}
      .stMainBlockContainer, .block-container {padding:0 !important; max-width:100% !important;}
      [data-testid="stAppViewContainer"] {background:#F3F5FA;}
      iframe {height:100vh !important; border:0; display:block;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=True)
