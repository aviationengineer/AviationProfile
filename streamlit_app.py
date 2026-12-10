"""Ehsan Ullah — Aviation AI Analytics Portfolio (Streamlit host).

Serves the self-contained index.html portfolio full-page so the same
build runs on Streamlit Community Cloud and GitHub Pages.
"""

from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Ehsan Ullah — Aviation AI Analytics Portfolio",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {border: none !important; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=2400, scrolling=True)
