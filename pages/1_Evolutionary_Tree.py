from __future__ import annotations

import streamlit as st

from marsupials_data import MARSUPIAL_ORDERS, TIMELINE

st.set_page_config(page_title="Evolutionary Tree | Marsupial Atlas", page_icon="🌿", layout="wide")

st.title("🌿 Marsupial Family Connections")
st.write(
    "Marsupials share deep ancestry, but distinct lineages evolved specialized traits in isolation across continents."
)

st.subheader("Simplified Relationship Tree")
st.markdown(
    """
```text
Marsupialia
├── American lineages
│   ├── Didelphimorphia (opossums)
│   ├── Paucituberculata (shrew opossums)
│   └── Microbiotheria (monito del monte)
└── Australasian lineages (Australidelphia)
    ├── Peramelemorphia (bandicoots, bilbies)
    ├── Dasyuromorphia (quolls, devils)
    └── Diprotodontia (kangaroos, koalas, wombats)
```
    """
)

st.subheader("Order-by-Order Snapshot")
for order, data in MARSUPIAL_ORDERS.items():
    with st.expander(order, expanded=False):
        st.write(data["summary"])
        st.markdown(f"**Primary regions:** {', '.join(data['regions'])}")
        st.markdown("**Shared traits:**")
        for trait in data["traits"]:
            st.markdown(f"- {trait}")

st.subheader("Evolution Timeline")
for time, event in TIMELINE:
    st.markdown(f"- **{time}** — {event}")

st.caption("Note: This page is a conceptual overview and not a full phylogenetic reconstruction.")
