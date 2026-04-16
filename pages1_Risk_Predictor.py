import streamlit as st
import time
import random

# Apply MedAI Pro Dark Theme Config
st.set_page_config(
    page_title="Risk Predictor | MedAI Pro", 
    page_icon="⚠️",
    layout="wide", 
    initial_sidebar_state="collapsed" 
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    html, body, [class*="st-"] { font-family: 'Inter', sans-serif; }
    .stApp { background-color: #09090b; color: #f4f4f5; }
    .stAlert { background-color: #18181b; border-left: 4px solid #14b8a6; color: #e4e4e7; }
    .risk-card {
        background: rgba(24, 24, 27, 0.7);
        border: 1px solid #27272a;
        border-radius: 12px; padding: 20px;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.error("🔒 Security Alert: Please authenticate via the Main Access Portal first.")
    st.stop()

# Ab check kariye ki kya Patient ko access hai?
if st.session_state.role not in ["Patient", "Admin", "Doctor"]:
    st.warning("🚫 Access Denied: Insufficient clearance for Predictive Analytics.")
    st.stop()

st.markdown("<h2 style='color:#2dd4bf;'>AI Disease Risk Predictor</h2>", unsafe_allow_html=True)
st.markdown("<p style='color:#a1a1aa;'>Powered by Indian Health Demographics & Real-time Biometrics</p>", unsafe_allow_html=True)

st.markdown("---")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("#### Patient Vitals Form")
    patient_name = st.selectbox("Select Patient Profile", ["Self (Rahul Verma)", "Aarav Patel (IND-101)", "Meera Iyer (IND-102)"])
    age = st.slider("Chronological Age", 18, 100, 45)
    bmi = st.number_input("Body Mass Index (BMI)", 15.0, 40.0, 24.5)
    glucose = st.number_input("Fasting Glucose (mg/dL)", 70, 300, 95)

with col2:
    st.markdown("#### Clinical Indicators")
    bp_sys = st.slider("Systolic BP", 90, 200, 120)
    bp_dia = st.slider("Diastolic BP", 60, 130, 80)
    family_history = st.checkbox("Family History of Cardiac Disease?")
    smoker = st.checkbox("Current Smoker / Tobacco Use?")

if st.button("Generate Risk Analysis", use_container_width=True):
    with st.spinner("Analyzing parameters against MedAI Indian Health Cohorts..."):
        time.sleep(1.5)
        
        # Mock calculation
        risk_score = 10
        if bmi > 25: risk_score += 15
        if glucose > 120: risk_score += 25
        if bp_sys > 140: risk_score += 20
        if family_history: risk_score += 15
        if smoker: risk_score += 15
        
        # Real-time variation
        risk_score += random.randint(-5, 5)
        risk_score = min(max(risk_score, 0), 100)
        
        st.markdown("---")
        st.markdown("### Predictive Findings")
        
        r1, r2 = st.columns(2)
        with r1:
            color = "#14b8a6" if risk_score < 40 else ("#f59e0b" if risk_score < 70 else "#ef4444")
            st.markdown(f"""
            <div class='risk-card'>
                <h4 style='color:#a1a1aa;'>Calculated Risk Index</h4>
                <h1 style='color:{color}; font-size: 48px; margin:0;'>{risk_score}%</h1>
            </div>
            """, unsafe_allow_html=True)
            
        with r2:
            st.markdown("<div class='risk-card'>", unsafe_allow_html=True)
            if risk_score < 40:
                st.success("🟢 Low Risk: Continue routine health checks.")
            elif risk_score < 70:
                st.warning("🟠 Moderate Risk: Consultation with Dr. Rajesh Sharma is recommended.")
            else:
                st.error("🔴 High Risk: Urgent intervention required. Tele-consultation triggered.")
            st.markdown("</div>", unsafe_allow_html=True)