import streamlit as st
st.title("Hello World")
st.header("My first streamlit")
name=("Enter your name")
st.write(name)
if st.button("click me"):
    st.write("This button was clicked")
age=st.number_input("Enter your age")
age =st.slider("Select your age", 1, 100)
course =st.selectbox("Select your course", ["Python", "Java", "C++"]) 
agree=st.checkbox("I agree to the terms and conditions") 
gender=st.radio("Select your gender", ["Male", "Female", "Other"])  
question=st.text_area("Enter your question") 

upload=st.file_uploader("Upload your resume",type=("txt","pdf"))
sidebar=st.sidebar.title("Sidebar")
st.sidebar.selectbox("Choose your course",["Java","Python","HTML"])
col1,col2=st.columns(2)
with col1:
    st.header("Input")
with col2:
    st.header("Output")    
prompt=st.chat_input("Ask Something...")
if prompt:
    with st.chat_message("user"):
        st.write(prompt)    
    with st.char_message("assistant"):
        st.write("This is an AI Assistant")

