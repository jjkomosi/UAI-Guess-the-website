from __future__ import annotations

import streamlit as st

from marsupials_data import FEATURED_SPECIES, MARSUPIAL_ORDERS

st.set_page_config(page_title="Species Explorer | Marsupial Atlas", page_icon="🧭", layout="wide")

st.title("🧭 Species Explorer")
st.write("Browse key marsupials and compare species by order, habitat, and conservation status.")

orders = ["All"] + sorted(MARSUPIAL_ORDERS.keys())
selected_order = st.selectbox("Filter by order", options=orders)

if selected_order == "All":
    filtered = FEATURED_SPECIES
else:
    filtered = [sp for sp in FEATURED_SPECIES if sp["order"] == selected_order]

st.metric("Species shown", len(filtered))

for sp in filtered:
    with st.container(border=True):
        left, right = st.columns([2.2, 1.2])
        with left:
            st.subheader(sp["name"])
            st.caption(sp["scientific"])
            st.markdown(f"**Order:** {sp['order']}")
            st.markdown(f"**Habitat:** {sp['habitat']}")
            st.markdown(f"**Diet:** {sp['diet']}")
            st.markdown(f"**Typical size:** {sp['size']}")
        with right:
            st.markdown(f"**Conservation status**\n\n{sp['status']}")
            st.success(sp["fact"])
