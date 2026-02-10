from __future__ import annotations

import streamlit as st

from marsupials_data import FEATURED_SPECIES, MARSUPIAL_ORDERS

st.set_page_config(
    page_title="Marsupial Atlas",
    page_icon="🦘",
    layout="wide",
)

st.markdown(
    """
    <style>
    .main {
        background: linear-gradient(180deg, #f6fbff 0%, #eef9f3 100%);
    }
    .hero {
        background: linear-gradient(120deg, #0f766e, #2563eb);
        color: white;
        padding: 2.4rem;
        border-radius: 18px;
        box-shadow: 0 10px 30px rgba(37, 99, 235, 0.2);
        margin-bottom: 1rem;
    }
    .chip {
        display: inline-block;
        background: rgba(255,255,255,0.2);
        margin-right: 0.5rem;
        margin-top: 0.3rem;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        font-size: 0.88rem;
    }
    .card {
        background: white;
        border-radius: 14px;
        padding: 1rem 1.1rem;
        box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
        border: 1px solid #e2e8f0;
        min-height: 170px;
    }
    .stat {
        background: white;
        border-left: 4px solid #14b8a6;
        border-radius: 10px;
        padding: 0.6rem 0.8rem;
        box-shadow: 0 3px 10px rgba(15, 23, 42, 0.06);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="hero">
        <h1 style="margin-bottom:0.3rem;">Marsupial Atlas</h1>
        <p style="font-size:1.05rem; margin-bottom:0.7rem;">
            Explore the world's marsupials — from iconic kangaroos to elusive shrew opossums.
            Learn how major lineages are connected, where they live, and what makes each group unique.
        </p>
        <span class="chip">Biogeography</span>
        <span class="chip">Evolution</span>
        <span class="chip">Conservation</span>
        <span class="chip">Species Profiles</span>
    </section>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)
col1.markdown(f"<div class='stat'><strong>{len(MARSUPIAL_ORDERS)}</strong><br/>Major Orders</div>", unsafe_allow_html=True)
col2.markdown(f"<div class='stat'><strong>{len(FEATURED_SPECIES)}</strong><br/>Featured Species</div>", unsafe_allow_html=True)
col3.markdown("<div class='stat'><strong>3 continents</strong><br/>Primary distribution</div>", unsafe_allow_html=True)

st.markdown("### Meet the Major Orders")
order_cols = st.columns(3)
for idx, (order, data) in enumerate(MARSUPIAL_ORDERS.items()):
    with order_cols[idx % 3]:
        traits_html = "".join(f"<li>{trait}</li>" for trait in data["traits"])
        st.markdown(
            f"""
            <div class='card'>
                <h4 style='margin-bottom: 0.3rem;'>{order}</h4>
                <p style='margin-bottom:0.4rem;'>{data['summary']}</p>
                <small><strong>Regions:</strong> {", ".join(data['regions'])}</small>
                <ul style='margin-top:0.4rem;'>{traits_html}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.info("Use the sidebar to navigate to Evolutionary Tree, Species Explorer, and Conservation Story pages.")
