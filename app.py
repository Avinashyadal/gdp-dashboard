import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 GDP Dashboard")

# Sample data
data = {
    "Country": ["USA", "China", "India", "Germany", "UK"],
    "GDP (Trillion $)": [25.46, 17.96, 3.73, 4.22, 3.13]
}

df = pd.DataFrame(data)

# Display table
st.subheader("GDP Table")
st.dataframe(df)

# Plot chart
st.subheader("GDP Chart")
fig = px.bar(df, x="Country", y="GDP (Trillion $)", color="Country", title="GDP by Country")
st.plotly_chart(fig)
