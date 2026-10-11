from __future__ import annotations

import os
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from pymongo import MongoClient

RESULTS = Path("/project/results")
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
MONGO_DB = os.getenv("MONGO_DB", "healthcare")

st.set_page_config(page_title="Healthcare Big Data Dashboard", page_icon="🏥", layout="wide")

st.title("🏥 Healthcare Big Data Management & Analytics")
st.caption("Academic prototype using synthetic healthcare data — not for clinical decision-making.")


def read_result(name: str) -> pd.DataFrame:
    path = RESULTS / name
    if not path.exists():
        return pd.DataFrame()
    try:
        return pd.read_csv(path)
    except Exception:
        return pd.DataFrame()

kpis = read_result("kpis.csv")
department = read_result("department_summary.csv")
monthly = read_result("monthly_volume.csv")
tests = read_result("top_tests.csv")
flags = read_result("flag_summary.csv")
alerts = read_result("high_risk_patients.csv")
notes = read_result("clinical_notes_summary.csv")

if kpis.empty:
    st.warning("Analytics results are not available yet. Complete the Spark step, then refresh this page.")
    st.stop()

k = kpis.iloc[0]
cols = st.columns(5)
cols[0].metric("Lab tests", f"{int(k.total_lab_tests):,}")
cols[1].metric("Unique patients", f"{int(k.unique_patients):,}")
cols[2].metric("Abnormal tests", f"{int(k.abnormal_tests):,}")
cols[3].metric("Abnormal rate", f"{float(k.abnormal_rate_pct):.2f}%")
cols[4].metric("Avg TAT", f"{float(k.avg_turnaround_hours):.2f} h")

st.divider()

left, right = st.columns(2)
with left:
    st.subheader("Lab volume by department")
    if not department.empty:
        fig = px.bar(department, x="department", y="lab_tests", hover_data=["unique_patients", "abnormal_rate_pct"])
        fig.update_layout(xaxis_title="Department", yaxis_title="Lab tests")
        st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Lab status distribution")
    if not flags.empty:
        fig = px.pie(flags, names="calculated_flag", values="count", hole=0.45)
        st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Monthly lab-test trend")
    if not monthly.empty:
        fig = px.line(monthly, x="month", y="lab_tests", markers=True)
        fig.update_layout(xaxis_title="Month", yaxis_title="Lab tests")
        st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Top 15 tests")
    if not tests.empty:
        fig = px.bar(tests.sort_values("test_count"), x="test_count", y="test_name", orientation="h")
        fig.update_layout(xaxis_title="Test count", yaxis_title="Test")
        st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Department analytics table")
if not department.empty:
    st.dataframe(department, use_container_width=True, hide_index=True)

st.subheader("High-frequency abnormal-test patients")
if not alerts.empty:
    st.dataframe(alerts, use_container_width=True, hide_index=True)

st.subheader("Semi-structured clinical note volume")
if not notes.empty:
    st.dataframe(notes, use_container_width=True, hide_index=True)

st.divider()
st.subheader("MongoDB demonstration")
try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=1000)
    client.admin.command("ping")
    db = client[MONGO_DB]
    patient_docs = db["patients"].estimated_document_count()
    alert_docs = db["analytics_alerts"].estimated_document_count()
    a, b = st.columns(2)
    a.metric("MongoDB patient documents", f"{patient_docs:,}")
    b.metric("MongoDB analytics alerts", f"{alert_docs:,}")
    with st.expander("Example MongoDB document"):
        sample = db["patients"].find_one({}, {"_id": 0})
        st.json(sample or {"message": "No patient documents found yet."})
    client.close()
except Exception as exc:
    st.info(f"MongoDB is not ready yet: {exc}")
