import streamlit as st

st.title('Session State')
st.header('Counter')

# Initialize
if 'counter' not in st.session_state:
    st.session_state.counter = 0

# Button
if st.button('Add 1'):
    st.session_state.counter += 1

# Display
st.write(st.session_state.counter)
