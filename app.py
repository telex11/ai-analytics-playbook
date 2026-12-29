"""Streamlit TCO & Token Cost Estimator for AI & Analytics."""

import streamlit as st
from tco_estimator import TCOConfig, estimate_tco

st.set_page_config(page_title="AI & Analytics TCO Estimator", page_icon="🧮", layout="wide")

st.title("🧮 AI & Analytics TCO & ROI Estimator")
st.caption("Model variable LLM token spend, semantic cache savings, and analyst time ROI")

with st.sidebar:
    st.header("Usage & Scale")
    active_users = st.slider("Active Business Users", 10, 2000, 250, step=10)
    queries_per_day = st.slider("Queries / User / Day", 1.0, 20.0, 4.0, step=0.5)
    cache_hit = st.slider("Semantic Cache Hit Rate (%)", 0, 80, 25, step=5) / 100.0

    st.header("Model & Infra Cost")
    input_tokens = st.number_input("Avg Input Tokens / Query", 500, 20000, 2500, step=250)
    output_tokens = st.number_input("Avg Output Tokens / Query", 100, 5000, 450, step=50)
    input_price = st.number_input("Input Price ($ / 1M tokens)", 0.01, 20.0, 0.15, step=0.05)
    output_price = st.number_input("Output Price ($ / 1M tokens)", 0.01, 60.0, 0.60, step=0.05)
    infra_fixed = st.number_input("Fixed Infra / Hosting ($ / month)", 0.0, 5000.0, 250.0, step=50.0)

    st.header("Business Value")
    mins_saved = st.slider("Analyst Minutes Saved / Query", 1.0, 30.0, 8.0, step=1.0)
    hourly_rate = st.number_input("Blended Analyst Rate ($ / hr)", 20.0, 200.0, 65.0, step=5.0)

cfg = TCOConfig(
    active_users=active_users,
    queries_per_user_per_day=queries_per_day,
    avg_input_tokens=input_tokens,
    avg_output_tokens=output_tokens,
    input_cost_per_1m_usd=input_price,
    output_cost_per_1m_usd=output_price,
    cache_hit_rate=cache_hit,
    infra_fixed_monthly_usd=infra_fixed,
    minutes_saved_per_query=mins_saved,
    analyst_hourly_rate_usd=hourly_rate,
)

res = estimate_tco(cfg)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Monthly Queries", f"{res['monthly_queries']:,}")
c2.metric("Total Monthly Cost", f"${res['total_monthly_cost_usd']:,.2f}", f"${res['cost_per_query_usd']:.4f} / query")
c3.metric("Analyst Hours Saved", f"{res['analyst_hours_saved']:,} hrs")
c4.metric("Estimated ROI Multiple", f"{res['roi_multiple']}x", f"${res['net_monthly_value_usd']:,.0f} net/mo")

st.divider()
st.subheader("Monthly Cost vs. Value Breakdown")
st.json(res)
