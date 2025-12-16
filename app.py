# app.py

import streamlit as st
from css_engine.notion_utils import fetch_signals, write_back, reset_notion
from css_engine.engine import score_signals
from css_engine.trello_utils import push_tier1, reset_trello

st.title("CSS — Creator Signal Scoring Engine")

signals = fetch_signals()

if st.button("▶️ Run scoring (dry run)"):
    df = score_signals(signals)
    st.dataframe(df[["impact_score", "tier", "programme_hint", "signal_text"]])
    st.success("Dry run complete.")

if st.button("🚀 Run scoring + push to Trello"):
    df = score_signals(signals)
    write_back(signals)
    push_tier1(signals)
    st.dataframe(df.head(10))
    st.success("Scoring complete and Tier-1 pushed to Trello.")

if st.button("🔁 Reset demo state"):
    reset_notion(signals)
    reset_trello()
    st.warning("Demo state reset.")
