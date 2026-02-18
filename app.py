import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import os
from sklearn.linear_model import LinearRegression
import numpy as np

st.title('Salary Predictor')

DATA_PATH = 'C:/Users/Asus/OneDrive/Documents/Iauro Certification2/Streamlit/data/Salary_Data.csv'

# Check file first
if not os.path.exists(DATA_PATH):
    st.error("Salary_Data.csv not found. Please upload the file.")
    st.stop()

# Load data
data = pd.read_csv(DATA_PATH)

x_col = 'YearsExperience'
y_col = 'Salary'

# Train model
lr = LinearRegression()
x = np.array(data[x_col]).reshape(-1, 1)
y = np.array(data[y_col])
lr.fit(x, y)

nav = st.sidebar.radio('Navigation', ['Home', 'Prediction', 'Contribute'])

# ---------------- HOME ----------------
if nav == 'Home':
    if st.checkbox('Show Table'):
        st.write(data)

    graph = st.selectbox('Graph Type', ['Interactive', 'Non-Interactive'])
    val = st.slider('Filter Years', 0, 20)
    filtered = data[data[x_col] >= val]

    if graph == 'Non-Interactive':
        fig, ax = plt.subplots()
        ax.scatter(filtered[x_col], filtered[y_col])
        st.pyplot(fig)

    else:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=filtered[x_col], y=filtered[y_col], mode='markers'))
        st.plotly_chart(fig)

# ---------------- PREDICTION ----------------
if nav == 'Prediction':
    st.header("Predict Salary")

    exp = st.number_input('Enter experience', 0.0, 20.0, step=0.5)

    if st.button("Predict Salary"):
        pred = lr.predict([[exp]])[0]
        st.success(f"Estimated Salary: ₹{pred:,.0f}")

# ---------------- CONTRIBUTE ----------------
if nav == 'Contribute':
    st.header("Contribute New Data")

    with st.form("contribution_form"):
        new_exp = st.number_input("Years of Experience", 0.0, 50.0, step=0.5)
        new_salary = st.number_input("Salary", 0, step=1000)
        submitted = st.form_submit_button("Submit")

        if submitted:
            new_row = pd.DataFrame([[new_exp, new_salary]], columns=[x_col, y_col])
            new_row.to_csv(DATA_PATH, mode='a', header=False, index=False)
            st.success("Data added successfully")

