import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Page configuration

st.set_page_config(
    page_title="Healthcare Analytics Dashboard",
    layout="wide"
)

st.title("Healthcare Analytics Dashboard")
st.caption("Analysis of simulated patient and hospital data.")

# 2. Load patient data

patients = pd.read_csv("patients.csv")

# 3. Department filter

st.sidebar.header("Filters")

departments = ["All"] + sorted(
    patients["department"].unique().tolist()
)

selected_department = st.sidebar.selectbox(
    "Department",
    departments
)

if selected_department != "All":
    patients = patients[
        patients["department"] == selected_department
    ]

# 4. Calculate summary metrics

total_patients = len(patients)

average_stay = patients["length_of_stay"].mean()

average_cost = patients["treatment_cost"].mean()

recovery_rate = (
    (patients["outcome"] == "Recovered").mean() * 100
)

# 5. Display summary metrics

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Patients", total_patients)

col2.metric(
    "Average Length of Stay",
    f"{average_stay:.1f} days"
)

col3.metric(
    "Average Treatment Cost",
    f"${average_cost:,.2f}"
)

col4.metric(
    "Recovery Rate",
    f"{recovery_rate:.1f}%"
)

# 6. Patient admissions by department

admissions = (
    patients.groupby("department")
    .size()
    .reset_index(name="patients")
)

admissions_chart = px.bar(
    admissions,
    x="department",
    y="patients",
    title="Patient Admissions by Department"
)

st.plotly_chart(admissions_chart)

# 7. Average treatment cost by department

department_cost = (
    patients.groupby("department")["treatment_cost"]
    .mean()
    .reset_index()
)

cost_chart = px.bar(
    department_cost,
    x="department",
    y="treatment_cost",
    title="Average Treatment Cost by Department"
)

st.plotly_chart(cost_chart)

# 8. Patient outcomes

outcomes = (
    patients.groupby("outcome")
    .size()
    .reset_index(name="count")
)

outcome_chart = px.pie(
    outcomes,
    names="outcome",
    values="count",
    title="Patient Outcomes"
)

st.plotly_chart(outcome_chart)

# 9. Patient records

st.subheader("Patient Records")

st.dataframe(patients, hide_index=True)
