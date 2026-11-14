import streamlit as st
import pandas as pd

st.title("Monthly Temperature")
data= pd.DataFrame({
    "month":["January","February","March","April","May","June","July","August","September","October","November","December"],
    "temperature":[5,7,12,23,24,27,35,38,24,20,12,8],
})
st.line_chart(data, x="month", y="temperature")
st.bar_chart(data, x="month", y="temperature")
st.area_chart(data, x="month", y="temperature")

st.title("Hourly Temperature")
data = pd.DataFrame({
    "hour":["12","13","14","15"],
    "temperaturee":[20,21,24,27]
})
st.bar_chart(data, x="hour", y="temperaturee")




