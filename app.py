import streamlit as st
import numpy as np
import pandas as pd
import pickle

with open("Ev_behavior.pkl", "rb") as f:
    model = pickle.load(f)

st.title("EV Charging Behavior & Financial Risk Prediction")

st.subheader("Enter EV Details")

Age  = st.number_input("Age(Age of the EV user)")
City_Tier = st.selectbox("City_Tier", ['Tier5', 'Tier2', 'Tier1', 'Tier4', 'Tier3'])

EV_Type = st.selectbox("EV_Type", ['5KW', '4KW', '2KW', '3KW'])

Battery_Capacity_kWh  = st.number_input("Battery_Capacity_kWh(Battery capacity of the EV in kilowatt-hours)",
                         value=0.0, format="%.1f")

Charging_Sessions_Per_Month  = st.number_input("Charging_Sessions_Per_Month(Number of charging sessions performed per month)")