import streamlit as st
import requests
API_URL="http://127.0.0.1:8000/predict"
st.title('insurance premium category predictor')
st.markdown("Enter your details below:")
age=st.number_input("age",min_value=0,max_value=100,value=30)
weight=st.number_input("weight in kg",min_value=0.0,max_value=100.0,value=40.0,step=0.1)
height=st.number_input("height in mts",min_value=1.0,max_value=2.5,value=1.6,step=0.1)
income_lpa=st.number_input("annual income",min_value=0.0,value=3.0,step=0.1)
smoker=st.selectbox("are you a smoker",options=[True,False])
city=st.text_input("city",value='Mumbai')
occupation=st.selectbox("occupation",options=['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'])
if st.button("Predict premium category"):
    input_data={
        "age":age,
        "weight":weight,
        "height":height,
        "income_lpa":income_lpa,
        "smoker":smoker,
        "city":city,
        "occupation":occupation
        }
    try:
        response=requests.post(API_URL,json=input_data)
        if response.status_code==200:
            result=response.json()
            st.success(f"predicted premium category:**{result['predicted_category']}**")
        else:
            st.error(f"API Error:{response.status_code}-{response.text}")
    except requests.exceptions.ConnectionError:
        st.error("could not connect to the fast api server , make sure its availability")



