import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.title('Salary Predictor')
data=pd.read_csv('data/Salary_Data.csv')
nav=st.sidebar.radio('Navigation',['Home','Prediction','Contribute'])

if nav=='Home':
    st.image('money.png',width=800)
    if st.checkbox('Show table'):
        st.table(data)

if nav=='Prediction':
    st.write('Prediction')

if nav=='Contribute':
    st.write('Contribute')


