import streamlit as st
import pandas as pd
import numpy as np
import time
# numpy array
a = [1, 2, 3, 4, 5]
n = np.array(a)
nd = np.reshape(n, (1, 5))

st.write(n)
st.write(nd)

# dataframe
dic = {
    'name': ['harsh', 'gupta'],
    'age': [20, 21]
}
df = pd.DataFrame(dic)
st.dataframe(df)

# random numbers
data = np.random.randint(1, 100, 10)
st.dataframe(data, use_container_width=True)

st.table(dic)
st.json(dic)
st.write(dic)

@st.cache
def ret_time():
    time.sleep(5)
    return time.time()
if st.checkbox('1'):
    st.write(ret_time())
