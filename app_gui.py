import streamlit as st
import requests

st.set_page_config(page_title='Predictive Modeling for Agriculture',layout='centered')
st.title('Crop Recommendation App')
st.write('Enter the Measurement of K (Potassium) below to get crop recommendation')


def reset_form():
    st.session_state.k = 50.0
if 'k' not in st.session_state:
    reset_form()


with st.form(key='crop_recommendation_form'):
    k=st.number_input('Potassium (K)',min_value=0.0,value=50.0)
    
    col1,col2=st.columns(2)
    submit_button=col1.form_submit_button(label='Predict',use_container_width=True)
    reset_button=col2.form_submit_button(label='Reset',use_container_width=True,on_click=reset_form)

if submit_button:
    input_data={
        "features":{
            "K":st.session_state.k
        }
    }

    try:
        response=requests.post('http://127.0.0.1:5000/predict',json=input_data)
        if response.status_code==200:
            result=response.json()
            prediction=result.get('prediction_1',None)
            if prediction is not None:
                st.success(f"The recommended crop is: {prediction}")
            else:
                st.error("Prediction not returned from API")
        else:
            st.error("Error in API request")
    except Exception as e:
        st.error(f"An error occurred: {e}")                