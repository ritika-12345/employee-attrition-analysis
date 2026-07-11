import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="HR Attrition Dashboard", layout="wide")

df = pd.read_csv('data/WA_Fn-UseC_-HR-Employee-Attrition.csv')

st.title("Employee Attrition Dashboard")

# KPI row
col1, col2, col3, col4 = st.columns(4)
attrition_rate = (df['Attrition'] == 'Yes').mean() * 100
col1.metric("Overall Attrition", f"{attrition_rate:.1f}%")

ot_yes = df[df['OverTime']=='Yes']['Attrition'].eq('Yes').mean() * 100
ot_no = df[df['OverTime']=='No']['Attrition'].eq('Yes').mean() * 100
col2.metric("Overtime Attrition", f"{ot_yes:.1f}%", f"{ot_yes - ot_no:.1f}pp vs non-overtime")

income_gap = df[df['Attrition']=='No']['MonthlyIncome'].mean() - df[df['Attrition']=='Yes']['MonthlyIncome'].mean()
col3.metric("Income Gap (Leavers)", f"-${income_gap:,.0f}")

col4.metric("Model Recall", "66.0%")

st.divider()

# Interactive filter
department = st.selectbox("Filter by Department", ["All"] + df['Department'].unique().tolist())
filtered_df = df if department == "All" else df[df['Department'] == department]

# Chart
fig, ax = plt.subplots(figsize=(8,4))
sns.countplot(data=filtered_df, x='JobLevel', hue='Attrition', palette='Set2', ax=ax)
ax.set_title("Attrition by Job Level")
st.pyplot(fig)