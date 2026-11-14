import streamlit as st
import pandas as pd
import requests
import plotly.express as px

st.title("Weather Trend")

url = "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&hourly=temperature_2m"

response = requests.get(url)
data = response.json()

hourly_data = data["hourly"]

df = pd.DataFrame({
    "Time": pd.to_datetime(hourly_data["time"]),
    "Temperature (C)": hourly_data["temperature_2m"],
})

df.set_index("Time", inplace=True)

st.line_chart(df)

monthly_url = "https://seasonal-api.open-meteo.com/v1/seasonal?latitude=52.52&longitude=13.41&monthly=temperature_2m_mean"

monthly_response = requests.get(monthly_url)
monthly_json = monthly_response.json()

monthly_data = monthly_json["monthly"]

monthly_df = pd.DataFrame({
    "Time": pd.to_datetime(monthly_data["time"]),
    "Temperature (C)": monthly_data["temperature_2m_mean"],
})

monthly_df.set_index("Time", inplace=True)

st.line_chart(monthly_df)
