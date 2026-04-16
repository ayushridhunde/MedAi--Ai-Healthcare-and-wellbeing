import streamlit as st

st.header("🧠 AI Mental Health Companion")

mood_input = st.text_area("How are you feeling today?", placeholder="Type your thoughts here...")

if st.button("Analyze Mood"):
    if "sad" in mood_input.lower() or "stressed" in mood_input.lower():
        st.warning("It seems like you're stressed. Let's try a 2-minute breathing exercise.")
    else:
        st.success("Great to hear that! Keep spreading positivity.")