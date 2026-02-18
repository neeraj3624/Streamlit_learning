import streamlit as st

st.title("User Information Form")

name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=1, max_value=120)
date = st.date_input("Select a date")
time = st.time_input("Select time")
agree = st.checkbox("I agree to terms")

address = st.text_area("Enter your address")
country = st.selectbox("Select your country", ["India", "USA", "UK"])
age_range = st.select_slider("Select age range", range(1, 100))

if st.button("Submit"):
    if agree:
        st.success("Form submitted")
        st.write("Name:", name)
        st.write("Age:", age)
        st.write("Date:", date)
        st.write("Time:", time)
        st.write("Country:", country)
        st.write("Age range:", age_range)
        st.write("Address:", address)
    else:
        st.warning("You must agree to terms")


st.radio('Select your gender',['Male','Female','Other'])
st.selectbox('Select your country',['India','USA','UK'])
st.select_slider('Select age range',range(1,100))
st.slider('Select age',1,100)
st.number_input('Enter your age',min_value=1,max_value=120)
st.date_input('Select a date')
st.time_input('Select time')
st.checkbox('I agree to terms')