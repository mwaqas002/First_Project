import streamlit as st
import pandas as pd
import numpy as np


import streamlit as st

st.title("Job Application Form")

name = st.text_input("First Name")
name1 = st.text_input("Last Name")
gender = st.radio("Select your Gender:",("Male","Female"))
st.write("You Selected:", gender)
col1, col2, col3 = st.columns(3)
with col1:
    BirthMonth = st.selectbox(
    "Birth Month",
    ["January", "February", "March", "April", "May", "June",
     "July", "August", "September", "October", "November", "December"])
with col2:
    BirthDate = st.selectbox(
    "Birth Date",
    list(range(1, 32)))
with col3:
    BirthYear = st.selectbox(
    "Birth Year",
    list(range(1950, 2026)))
st.write(f"Your Birth Date is: **{BirthMonth}, {BirthDate}, {BirthYear}**")
address = st.text_input("Address")
email = st.text_input("Email Address")
phonenumber = st.text_input("Phone Number")
resume = st.file_uploader("Upload Resume")
if resume is not None: 
    st.success("Resume Upload Successfully!")
    st.download_button(label="Download Resume",data=resume,file_name=resume.name,mime="application/pdf")
experience = st.slider("Years of Experience", 0, 20)
role = st.selectbox("Applying for", ["Data Scientist", "Data Analyst", "Assistant Manager"])
jobtype = st.radio("Job Type:",("On-Site","Remote"))
st.write("You Selected:", jobtype)
apply = st.button("Apply")

if apply:
    st.success("Application Submitted!")
    st.subheader("Application Summary")
    
    st.info(f"""
    **First Name:** {name} 

    **Last Name:** {name1} 

    **Gender:** {gender}

    **Address:** {address} 

    **EmailAddress:** {email} 

    **Phone Number:** {phonenumber} 

    **Experience:** {experience} years 

    **Role:** {role}
      
    **Job Type:** {jobtype}
    """)

    if resume is not None:
        st.subheader("Your Uploaded Resume:")
        st.write(f"**Resume:** {resume.name}")
        # To display the file, you can provide a download link:
        st.download_button(
            label="Download Resume",
            data=resume,
            file_name=resume.name,
             mime="application/PDF"
)