import streamlit as st
import json
from sql_lite_db import get_reports

from sql_lite_db import create_table 

st.set_page_config(
    page_title="AI Market Intelligence",
    layout="wide"
)

st.title("AI Market Intelligence Dashboard")
st.caption("Multi-Agent Financial News Analysis")

create_table()
reports = get_reports()

if not reports:
    st.warning("No reports available. Run main.py first.")

for row in reports:
    report_id, report_text, created_at = row

    report = json.loads(report_text)

    with st.expander(f"Report #{report_id} | {created_at}"):

        st.subheader("Market Summary")
        st.write(report["market_summary"])

        st.subheader("Opportunities")
        for item in report["opportunities"]:
            st.success(item)

        st.subheader("Risks")
        for item in report["risks"]:
            st.error(item)

        st.subheader("Uncertainties")
        for item in report["uncertainties"]:
            st.warning(item)

st.caption("AI-generated analysis. Financial claims are not independently verified.")