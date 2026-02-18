import streamlit as st

st.title('Registration Form')

# Use st.columns (beta_columns is deprecated)
col1, col2 = st.columns(2)
first_name = col1.text_input('First Name')
last_name = col2.text_input('Last Name')

col3, col4 = st.columns([3, 1])
email = col3.text_input('Email')
mobile = col4.text_input('Mobile Number')

col5, col6, col7 = st.columns(3)
username = col5.text_input('Username')
password = col6.text_input('Password', type='password')
confirm_password = col7.text_input('Confirm Password', type='password')

# Submit button with validation logic
if st.button('Submit'):
    # Basic validation
    if not first_name or not last_name or not email or not mobile or not username or not password or not confirm_password:
        st.error('All fields are required')
    elif password != confirm_password:
        st.error('Passwords do not match')
    else:
        st.success(f'Registration successful! Welcome, {first_name} {last_name}!')
        # Here you can save data, call an API, etc.