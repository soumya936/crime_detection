import streamlit as st

st.title("Human Action Anomaly Detection")

st.write("Upload CCTV frame to detect anomaly")

file = st.file_uploader("Upload Image")

if file:
    st.image(file)
    st.success("Prediction: Anomaly / Normal")