"""Filter and download a synthetic inventory dataset."""

import numpy as np
import pandas as pd
import streamlit as st

st.title("📊 DataFrame demo")
st.write("Filter a sample inventory table and export the visible records.")
st.caption("Example inventory only - it does not represent real business data.")

rng = np.random.default_rng(21)
row_count = 100
categories = ["Components", "Equipment", "Supplies"]
statuses = ["In stock", "Low stock", "On order"]
items = pd.DataFrame(
    {
        "Item ID": [f"ITEM-{i:03d}" for i in range(1, row_count + 1)],
        "Category": rng.choice(categories, row_count),
        "Status": rng.choice(statuses, row_count),
        "Quantity": rng.integers(0, 501, row_count),
        "Unit price (MYR)": np.round(rng.uniform(5, 250, row_count), 2),
    }
)

category_selection = st.multiselect(
    "Filter by category", categories, default=categories
)
status_selection = st.multiselect(
    "Filter by status", statuses, default=statuses
)
minimum_quantity = st.slider("Minimum quantity", 0, 500, 0, step=10)

filtered = items.loc[
    items["Category"].isin(category_selection)
    & items["Status"].isin(status_selection)
    & (items["Quantity"] >= minimum_quantity)
]

col1, col2 = st.columns(2)
col1.metric("Matching items", f"{len(filtered):,}")
col2.metric("Total units", f"{filtered['Quantity'].sum():,}")
st.dataframe(
    filtered,
    width="stretch",
    hide_index=True,
    column_config={
        "Unit price (MYR)": st.column_config.NumberColumn(
            "Unit price (MYR)", format="%.2f"
        )
    },
)
st.download_button(
    "Download filtered records (CSV)",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_inventory.csv",
    mime="text/csv",
)
