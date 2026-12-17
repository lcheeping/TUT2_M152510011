"""Introduction page for the Streamlit demo app."""

import streamlit as st

st.title("Welcome to Streamlit! 👋")
st.success("Choose a demo from the sidebar to explore the app.")

st.markdown(
    """
    Streamlit turns Python scripts into interactive web apps.
    This example demonstrates a **multipage app** with separate Python files
    connected using `st.Page` and `st.navigation`.

    ### Explore the pages
    - **📈 Plotting demo** - interactive charts with sample data.
    - **🌍 Mapping demo** - sample map markers around Melaka.
    - **📊 DataFrame demo** - filter, explore, and download sample records.

    ### Learn more
    - [Streamlit website](https://streamlit.io)
    - [Streamlit documentation](https://docs.streamlit.io)
    - [Multipage apps guide](https://docs.streamlit.io/develop/concepts/multipage-apps)
    """
)

st.info("All data in this starter app is synthetic and for demonstration only.")
