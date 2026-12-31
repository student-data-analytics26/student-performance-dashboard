import streamlit as st

CATEGORICAL = ["gender","race","parental_education","lunch","test_preparation_course"]

def render_filters(df):
    selected = {}
    for col in CATEGORICAL:
        options = sorted(df[col].dropna().astype(str).unique().tolist())
        selected[col] = st.sidebar.multiselect(
            col.replace("_"," ").title(), options, default=options, key=f"filter_{col}"
        )
    min_score = float(df["average_score"].min())
    max_score = float(df["average_score"].max())
    selected["score_range"] = st.sidebar.slider(
        "Average score range", min_value=0.0, max_value=100.0,
        value=(max(0.0, min_score), min(100.0, max_score)), step=1.0
    )
    selected["search"] = st.sidebar.text_input("Search (category keyword)")
    return selected

def apply_filters(df, selected):
    out = df.copy()
    for col in CATEGORICAL:
        values = selected.get(col, [])
        if values:
            out = out[out[col].astype(str).isin(values)]
    low, high = selected.get("score_range", (0,100))
    out = out[out["average_score"].between(low, high)]
    query = selected.get("search","").strip().lower()
    if query:
        mask = out[CATEGORICAL].astype(str).apply(
            lambda col: col.str.lower().str.contains(query, regex=False)
        ).any(axis=1)
        out = out[mask]
    return out
