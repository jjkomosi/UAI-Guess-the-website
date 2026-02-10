from __future__ import annotations

import streamlit as st

st.set_page_config(page_title="Conservation Story | Marsupial Atlas", page_icon="🌏", layout="centered")

st.title("🌏 Conservation Story")
st.write(
    "Marsupials are evolutionary treasures, but many species face pressure from habitat fragmentation, invasive predators,"
    " disease, and climate shifts."
)

st.markdown("### Key Threats")
threat_cols = st.columns(2)
with threat_cols[0]:
    st.error("**Habitat loss:** Clearing and altered fire regimes reduce shelter and food availability.")
    st.error("**Invasive species:** Foxes and feral cats strongly impact many small to medium marsupials.")
with threat_cols[1]:
    st.error("**Disease:** Tasmanian devils are affected by contagious facial tumor disease.")
    st.error("**Climate stress:** Heatwaves and changing rainfall alter breeding success and resource cycles.")

st.markdown("### Conservation Strategies")
st.markdown(
    """
- Predator-proof sanctuaries and fenced reserves
- Indigenous-led land management and cultural burning
- Captive breeding and reintroduction programs
- Long-term biodiversity monitoring and habitat restoration
- Community education and responsible pet management
    """
)

st.markdown("### What You Can Do")
st.info(
    "Support local conservation groups, reduce habitat disturbance, advocate for science-based policy,"
    " and learn about native species where you live."
)
