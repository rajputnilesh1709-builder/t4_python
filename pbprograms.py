import streamlit as st 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 

st.set_page_config(page_title="pbprograms",layout='wide')
st.title("PB programs")
############################# 
# PB Program NO 729 
############################# 
st.header("User Profile App")
name = st.text_input("Enter your name")
age = st.slider("Age",0,100,18)
gender= st.radio("Gender",['Male','Female','Other'])
hobbies = st.multiselect("Select Hobbies",['Reading','Gaming','music','travel'])
photo = st.file_uploader("Upload profile pic",type=['jpg','jpeg','png'])
if st.button("Submit profile"): 
    st.subheader("Profile details")
    st.write("Name:",name)
    st.write("Age:",age) 
    st.write("Gender:",gender)
    st.write("Hobbies:",",".join(hobbies))
    if photo:
        st.image(photo,caption='profile pic',width=200)

####################################### 
#PR Program 730
######################################
st.header("Vaccinated Dashboard")
with st.sidebar: 
    country=st.selectbox("Select country",['INDIA',"USA","UK","CANADA"])
total=st.number_input("Total population",min_value=1.0)
vaccinated=st.number_input("Total vaccinated",min_value=0)
if st.button("Calculated Percentage"): 
    percentage=(vaccinated/total)*100 
    st.write(f"The percentage vaccination for {country} is {percentage:.0f}%") 
    st.progress(min(int(percentage),100))
    if percentage>=70: 
        st.success("Good vaccination")
        st.balloons()
    else:
        st.warning("Poor vaccination")
        st.snow()
