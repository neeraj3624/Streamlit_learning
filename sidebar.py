import streamlit as st
import pandas as pd
import numpy as np  
import matplotlib.pyplot as plt 
import time as t
plt.style.use('ggplot')
data={
    'num':[x for x in range(1,11)],
    'square':[x**2 for x  in range(1,11)],
    'twice':[x*2 for x in range(1,11)],
    'thrice':[x*3 for x in range(1,11)]
}

df=pd.DataFrame(data=data)

st.sidebar.selectbox('Select a number',[1,2,3,4,5])


col=st.sidebar.selectbox('Select a colum',df.columns)
rad=st.sidebar.radio('Navigation',['Home','About','Contact'])
if rad=='Home':
    df=pd.DataFrame(data=data)
    col=st.sidebar.multiselect('Select a column',df.columns)
    st.write(df['num'],df[col])
    plt.plot(df['num'],df[col])
    st.pyplot(plt)
if rad=='About':
    process=st.progress(0)
    for i in range(101):
        process.progress(i)
        t.sleep(0.1)
    st.write('About')
    st.success('Show successs')
    st.info('Information')
    st.exception(RuntimeError('This is a runtime error'))
    st.warning('Show warning')
    st.error('Show error')




