"""Entrypoint for the four-page Streamlit demo app."""

import streamlit as st

st.set_page_config(
    page_title="Streamlit Multipage Demo",
    page_icon="🎈",
    layout="wide",
)

pages = [
    st.Page("app_pages/hello.py", title="Hello", icon="👋", default=True),
    st.Page("app_pages/plotting_demo.py", title="Plotting demo", icon="📈"),
    st.Page("app_pages/mapping_demo.py", title="Mapping demo", icon="🌍"),
    st.Page("app_pages/dataframe_demo.py", title="DataFrame demo", icon="📊"),
]

selected_page = st.navigation(pages)
st.sidebar.caption("Built with Streamlit 🎈")
selected_page.run()
