import streamlit as st

st.header("📍 Remote Care & Telemedicine")

pincode = st.text_input("Enter Pincode")
if st.button("Find Nearest Clinic"):
    # Dummy data logic
    st.info(f"Searching for healthcare centers near {pincode}...")
    st.write("1. Apollo Clinic - 2km away")
    st.write("2. City General Hospital - 5km away")