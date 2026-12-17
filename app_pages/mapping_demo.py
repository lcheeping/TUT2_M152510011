"""Map of synthetic sample points near Melaka, Malaysia."""

import numpy as np
import pandas as pd
import streamlit as st

st.title("🌍 Mapping demo")
st.write("Explore randomly generated example markers near Melaka, Malaysia.")
st.caption("These are synthetic locations, not verified real-world sites.")

count = st.slider("Number of map markers", 10, 200, 50, step=10)
rng = np.random.default_rng(7)
points = pd.DataFrame(
    {
        "latitude": 2.1896 + rng.normal(0, 0.035, count),
        "longitude": 102.2501 + rng.normal(0, 0.035, count),
    }
)
points.index = points.index + 1
points.index.name = "Point"

st.map(points, latitude="latitude", longitude="longitude", zoom=10)
with st.expander("View location coordinates"):
    st.dataframe(points, width="stretch")
st.download_button(
    "Download marker coordinates (CSV)",
    data=points.to_csv().encode("utf-8"),
    file_name="mapping_demo.csv",
    mime="text/csv",
)
