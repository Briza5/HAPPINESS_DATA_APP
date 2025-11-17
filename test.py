import streamlit as st
import plotly.express as px
import pandas as pd

st.title("In search of happiness")
df = pd.read_csv("happy.csv")
# headers = list(df[1:])
headers = df.columns.tolist()
headers = headers[1:]  # Exclude the first column if needed


print(df)
print(headers)
