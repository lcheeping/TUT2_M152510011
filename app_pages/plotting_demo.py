"""Interactive plotting examples using synthetic time-series data."""

import numpy as np
import pandas as pd
import streamlit as st

st.title("📈 Plotting demo")
st.write("Create different charts from reproducible sample data.")

left, middle, right = st.columns(3)
with left:
    chart_type = st.selectbox("Chart type", ["Line", "Area", "Bar"])
with middle:
    months = st.slider("Number of months", 6, 24, 12)
with right:
    series_count = st.slider("Data series", 1, 3, 2)

rng = np.random.default_rng(42)
dates = pd.date_range("2025-01-01", periods=months, freq="MS")
values = rng.normal(loc=4.0, scale=7.0, size=(months, series_count)).cumsum(axis=0)
values = np.round(100 + values, 1)
chart_df = pd.DataFrame(
    values,
    index=dates,
    columns=[f"Series {i + 1}" for i in range(series_count)],
)
chart_df.index.name = "Month"

if chart_type == "Line":
    st.line_chart(chart_df, color=["#0A8276", "#F97414", "#9C216E"][:series_count])
elif chart_type == "Area":
    st.area_chart(chart_df, color=["#0A8276", "#F97414", "#9C216E"][:series_count])
else:
    st.bar_chart(chart_df, color=["#0A8276", "#F97414", "#9C216E"][:series_count])

with st.expander("View chart data"):
    st.dataframe(chart_df, width="stretch")

st.download_button(
    "Download chart data (CSV)",
    data=chart_df.to_csv().encode("utf-8"),
    file_name="plotting_demo.csv",
    mime="text/csv",
)
