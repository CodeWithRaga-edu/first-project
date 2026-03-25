import streamlit as st
import pandas as pd
import numpy as np
import time
st.title("Registration Details")
with st.form("Registration Details"):
    col1, col2=st.columns(2)
    name1=col1.text_input("First Name")
    name2=col2.text_input("Last Name")
    email=st.text_input("email")
    password=st.text_input("password",type="password")
    options=st.radio("select an option",["female","male","others"])
    options=st.selectbox("select an option",["1nd year","2nd year","3rd year","4th year"])
    options=st.selectbox("select an option",["CSE","ECE","EEE","AIML","DS"])
    Age=st.number_input("enter your age",min_value=0,max_value=120,step=1)
    date=st.date_input("select Date")
    st.write("[google](https://www.mallareddyecw.com/index.html)")
    st.snow()
    st.balloons()
    progress_bar=st.progress(60)
    with st.spinner("waiting.."):
        time.sleep(2)
        st.write("process completed")
    agree = st.checkbox("I agree to terms and conditions")
    submit = st.form_submit_button("Submit")
    if(name1=="" and name2==""):
        st.write("please enter name")
    else:
        st.write('form submitted successfully')
    df=pd.read_csv("test.csv")
    st.dataframe(df.tail(10))
    st.subheader("Sanple Metric")
    #sample data editor
    st.subheader("Sample metric")
    st.metric("Accuracy", value=0.85, delta=+0.05)
    st.subheader("DataFrame")
    df=pd.read_csv("test.csv")
    st.dataframe(df.head())
    st.subheader("DataFram as table")
    st.dataframe(df.tail(10))
    st.subheader("Data Editor")
    edited_data=st.data_editor(df.head())
    st.title("Barchart")
    data=pd.DataFrame(np.random.randn(10,3),columns=["A","B","C"])
    st.bar_chart(data)
    st.line_chart(data)
    tab1, tab2, tab3= st.tabs(["Tab 1", "Tab 2", "Tab 3"])
with tab1:
    st.write("Content 1")
    st.text_input("enter your name in tab 1")
with tab2:
    st.write("content 2")
    st.text_input("enter your name in tab 2")
with tab3:
    st.write("content 3")
    st.text_input("enter your name in tab 3")
    