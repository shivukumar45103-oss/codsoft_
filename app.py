import pandas as pd
import numpy as np
import streamlit as st

# Project title
st.title("Titanic Survival Prediction")

st.write("Welcome to my Titanic Machine Learning Project!")

# Load dataset
data = pd.read_csv("titanic.csv")

# Display dataset
st.subheader("Titanic Dataset")
st.dataframe(data.head())

# Dataset information
st.subheader("Dataset Information")
st.write("Total passengers:", len(data))
st.write("Total columns:", len(data.columns))