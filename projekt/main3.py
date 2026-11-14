import streamlit as st
import pandas as pd
import requests
st.title("TITLE")

df = pd.read_csv("Average.csv")

average =df["Temperature"].mean()

print("Aaverage Tempeature",f"{average:.2f} F")
st.subheader("Temperature Data")
st.dataframe(df)

st.subheader("Temperature Chart")
st.line_chart(df["Temperature"])

st.subheader("Hottest Month and Coldest month")
if df.empty:
    st.warning("It cannot be found")

else:
    hottest_idx = df["Temperature"].idxmax()
    coldest_idx = df["Temperature"].idxmin()

    hottest_temp = df.loc[hottest_idx, "Temperature"]
    coldest_temp = df.loc[coldest_idx, "Temperature"]
    date_col = "Month" if "Month" in df.columns else None
    hottest_label = (
        df.loc[hottest_idx, date_col] if date_col else hottest_idx
    )
    coldest_label = (
        df.loc[coldest_idx, date_col] if date_col else coldest_idx
    )

    st.write(f"Hottest Month ({hottest_label}): {hottest_temp} F")

    st.write(f"Coldest Month ({coldest_label}): {coldest_temp} F")

