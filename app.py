import streamlit as st
import pandas as pd
from pathlib import Path
from filters import apply_filters, render_filters
from charts import render_all_charts

st.set_page_config(page_title="Student Performance Dashboard", page_icon="🎓", layout="wide")
st.title("🎓 Student Performance Dashboard")
st.caption("Explore student exam scores, compare groups, and discover performance patterns.")

DATA_PATH = Path(__file__).parent / "data" / "StudentsPerformance.csv"

@st.cache_data
def load_data(file_bytes=None):
    if file_bytes:
        from io import BytesIO
        df = pd.read_csv(BytesIO(file_bytes))
    else:
        df = pd.read_csv(DATA_PATH)
    df.columns = [str(c).strip().lower().replace("/", "_").replace(" ", "_") for c in df.columns]
    # Support common variants in the public Students Performance dataset
    rename = {
        "race_ethnicity": "race", "parental_level_of_education": "parental_education",
        "math_score": "math_score", "reading_score": "reading_score", "writing_score": "writing_score"
    }
    df = df.rename(columns=rename)
    required = ["gender","race","parental_education","lunch","test_preparation_course",
                "math_score","reading_score","writing_score"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError("CSV is missing required columns: " + ", ".join(missing))
    for c in ["math_score","reading_score","writing_score"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=["math_score","reading_score","writing_score"]).copy()
    for c in ["gender","race","parental_education","lunch","test_preparation_course"]:
        df[c] = df[c].fillna("Unknown").astype(str)
    df["total_score"] = df[["math_score","reading_score","writing_score"]].sum(axis=1)
    df["average_score"] = df["total_score"] / 3
    df["performance_band"] = pd.cut(df["average_score"], bins=[-1,49,69,84,100],
                                    labels=["Needs Support","Average","Good","Excellent"])
    df["student_id"] = range(1, len(df)+1)
    return df

st.sidebar.header("📂 Data")
uploaded = st.sidebar.file_uploader("Upload your CSV (optional)", type=["csv"])
try:
    df = load_data(uploaded.getvalue() if uploaded else None)
except Exception as e:
    st.error(f"Could not load dataset: {e}")
    st.stop()

st.sidebar.markdown("---")
st.sidebar.header("🎛️ Dashboard Filters")
filters = render_filters(df)
filtered = apply_filters(df, filters)

if st.sidebar.button("↩️ Reset filters", use_container_width=True):
    st.rerun()

total = len(filtered)
avg = filtered["average_score"].mean() if total else 0
pass_count = int((filtered["average_score"] >= 50).sum()) if total else 0
pass_pct = (pass_count/total*100) if total else 0
top = filtered["average_score"].max() if total else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Students", f"{total:,}")
c2.metric("Average score", f"{avg:.1f}/100")
c3.metric("Pass rate (50+)", f"{pass_pct:.1f}%")
c4.metric("Highest average", f"{top:.1f}")

st.info("All charts below respond to the same sidebar filters.")
if total == 0:
    st.warning("No records match these filters. Use Reset filters.")
else:
    render_all_charts(filtered)

with st.expander("🔎 View filtered student data"):
    st.dataframe(filtered, use_container_width=True, height=350)
    st.download_button("⬇️ Download filtered data (CSV)",
        filtered.to_csv(index=False).encode("utf-8"),
        "filtered_student_performance.csv", "text/csv")

st.sidebar.markdown("---")
st.sidebar.caption("Built with Python, Pandas, Matplotlib, Seaborn and Streamlit.")
