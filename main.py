import streamlit as st
import plotly.express as px
import pandas as pd

st.title("In search of happiness")
df = pd.read_csv("happy.csv")
headers = df.columns.tolist()
headers = headers[1:]
AXE_X = st.selectbox("Select the data for the X axis", options=headers)
AXE_Y = st.selectbox("Select the data for the Y axis", options=headers)

st.subheader(f"{AXE_X} and {AXE_Y} correlation")

figure = px.scatter(x=df[AXE_X], y=df[AXE_Y], labels={
    "x": AXE_X, "y": AXE_Y}, trendline="ols")
st.plotly_chart(figure)
