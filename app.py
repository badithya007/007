import streamlit as st

st.title("Simple Greeting App")

name = st.text_input("Enter your name:")
if name:
	st.write(f"Hello, {name}! 👋")

age = st.slider("Select your age:", min_value=0, max_value=120, value=30)
st.write(f"Selected age: {age}")

if st.button("Celebrate!"):
	st.balloons()



import streamlit as st
st.title("Welcome to Streamlit")
name = st.text_input("Enter your name")
if name: st.success(f"Hello {name}")
age = st.slider("Select your age", 1, 100)
st.write("Age:", age)
if st.button("Celebrate"): st.balloons()