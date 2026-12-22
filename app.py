import streamlit as st
from analysis import load_data, fastest_hospital

st.set_page_config(
    page_title="Mumbai Ambulance Access",
    layout="centered",
)

# Larger fonts & tighter layout for screenshots
st.markdown(
    """
    <style>
    .block-container {
        max-width: 900px;
        padding-top: 2rem;
    }
    html, body, [class*="css"] {
        font-size: 18px;
    }
    h1 {
        font-size: 2.6rem !important;
    }
    h2, h3 {
        font-size: 1.6rem !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 2.4rem !important;
    }
    [data-testid="stMetricLabel"] p {
        font-size: 1.05rem !important;
    }
    [data-testid="stCaptionContainer"] p {
        font-size: 1rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Mumbai Ambulance Access: Peak vs Midnight")
st.caption(
    "Analyzing how many sampled Mumbai neighborhoods can reach a major 24/7 hospital "
    "within 15 minutes during both peak rush hour and midnight."
)

# Load data from your analysis.py functions
df = load_data()
result = fastest_hospital()

total_areas = df["area_name"].nunique()
reachable_count = result["area_name"].nunique()
percent = (reachable_count / total_areas) * 100

# Top KPI cards
col1, col2, col3 = st.columns(3)
col1.metric("Areas ≤ 15 min (Both)", f"{reachable_count} / {total_areas}")
col2.metric("Citywide Coverage", f"{percent:.1f}%")
col3.metric("Qualifying Routes", len(result))

st.divider()

# Interactive zone filter
zones = ["All Zones"] + sorted(result["origin_zone"].unique().tolist())
selected_zone = st.selectbox("Filter by Zone", zones)

if selected_zone == "All Zones":
    filtered_view = result
else:
    filtered_view = result[result["origin_zone"] == selected_zone]

# Built-in horizontal bar chart (no matplotlib)
st.subheader("Qualifying Fast Routes by Zone (≤ 15 min at Both Peak & Midnight)")
zone_counts = filtered_view["origin_zone"].value_counts()
st.bar_chart(zone_counts, horizontal=True)

# Clean interactive table
st.subheader("Fastest Routes (Sorted Lowest to Highest)")
st.dataframe(filtered_view, use_container_width=True, hide_index=True)

st.caption(
    "Note: Hospital locations use real Mumbai coordinates; road distances and peak/midnight "
    "travel times are modeled estimates built with pandas."
)