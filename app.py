# ============================
# Streamlit Dashboard - Student Performance
# ============================

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ----------------------------
# 1️⃣ Page Setup
# ----------------------------
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# ----------------------------
# 2️⃣ Load Dataset
# ----------------------------
df = pd.read_csv('students.csv')

# ----------------------------
# 3️⃣ Header & Objective
# ----------------------------
st.title("🎓 Student Performance Dashboard")
st.markdown("""
**Objective:**  
Analyze student performance to identify trends, patterns, and areas for improvement.
""")
st.divider()

# ----------------------------
# 4️⃣ Key Metrics
# ----------------------------
st.subheader("📌 Key Statistics")
c1, c2, c3 = st.columns(3)

c1.metric("👩‍🎓 Total Students", df.shape[0])
c2.metric("🏆 Highest Score", round(df['Total_Score'].max(), 2))
c3.metric("📉 Lowest Score", round(df['Total_Score'].min(), 2))

st.divider()

# ----------------------------
# 5️⃣ Charts in Columns
# ----------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Average Total Score by Department")
    fig1, ax1 = plt.subplots(figsize=(7,5))
    sns.lineplot(x='Department', y='Total_Score', data=df, ax=ax1)
    plt.xticks(rotation=45)
    plt.ylabel("Average Total Score")
    plt.xlabel("Department")
    st.pyplot(fig1)

with col2:
    st.subheader("📈 Department vs Study_Hours_per_Week")
    fig2, ax2 = plt.subplots(figsize=(7,5))
    sns.lineplot(x='Department', y='Study_Hours_per_Week', data=df, ax=ax2)
    plt.ylabel("Study_Hours_per_Week")
    plt.xlabel(" Department")
    st.pyplot(fig2)

st.divider()

# ----------------------------
# 6️⃣ Dataset Preview (Expandable)
# ----------------------------
with st.expander("📂 View Dataset"):
    st.dataframe(df)

# ----------------------------
# 7️⃣ Highlighted Insights
# ----------------------------
st.subheader("🔍 Key Insights")
st.success("Engineering department has the highest average performance.")
st.info("Study hours show a positive relationship with total score.")
st.info("Attendance percentage is positively correlated with academic performance.")
st.warning("Some departments require additional academic support.")
st.success("Female students slightly outperform male students on average.")

# ----------------------------
# 8️⃣ Optional: Department Filter
# ----------------------------
st.divider()
st.subheader("Filter by Department (Optional)")
dept = st.selectbox(
    "Select Department",
    options=df['Department'].unique()
)

filtered_df = df[df['Department'] == dept]
st.write(f"Showing data for **{dept}**")
st.dataframe(filtered_df)
