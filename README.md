# MedAI Pro - Blockchain-Secured AI Healthcare Platform

MedAI Pro is an advanced, secure Electronic Health Record (EHR) management system powered by Blockchain technology and Artificial Intelligence. It provides a secure, role-based ecosystem for healthcare professionals and patients while offering AI-driven predictive insights into patient health risk factors.

## 🚀 Key Features

*   **Role-Based Access Control:** Secure, isolated dashboards tailored for Admins, Doctors, Nurses, and Patients.
*   **Blockchain-Secured EHR:** Protects patient health data using cryptographic hashing (SHA-256), ensuring immutability and preventing data tampering. Every record is stored as an immutable block.
*   **AI Disease Risk Predictor:** Integrated analytics engine capable of processing real-time biometrics (BMI, Fasting Glucose, Systolic/Diastolic BP) to predict cardiovascular and metabolic risks and trigger tele-consultations.
*   **Intuitive UI/UX:** Responsive, modern frontend interfaces displaying real-time patient metrics (Heart Rate, Blood Pressure, SpO2).

## 🛠️ Technology Stack

*   **Backend Server:** Flask (Python)
*   **Frontend UI:** HTML5, Vanilla CSS
*   **Database & Ledger:** SQLite3 integrated with Custom Blockchain Architecture
*   **Predictive Analytics:** Streamlit, Pandas, Scikit-learn, XGBoost
*   **Security layer:** Hashlib (SHA-256 Chain Validation)

## ⚙️ How to Run Locally

### 1. Prerequisites & Installation
Ensure you have Python installed. Then, install the required packages:
```bash
pip install -r requirements.txt
```

### 2. Run the Main Portal (Flask)
Start the primary medical platform including the login systems and dashboards:
```bash
python app.py
```
> Once running, access the portal via your browser at **`http://127.0.0.1:5000`**

### 3. Run the AI Risk Predictor (Streamlit)
To access the AI-based diagnostic tool, open a new terminal and run:
```bash
streamlit run pages1_Risk_Predictor.py
```
> The predictor dashboard will open at **`http://localhost:8501`**

---

### 💡 Background Execution (Windows Only)
For seamless operation without keeping console windows open on Windows:
*   Double-click `Run_Project_Background.bat` to launch the server silently.
*   Double-click `Stop_Project.bat` to cleanly terminate the server when done.

## 👥 Default Test Credentials

You can use the following default credentials to test the various portals:

| User Role | Login ID | Password    | User Name |
| :--- | :--- | :--- | :--- |
| **Admin** | `ADM101`  | password123 | Rohan |
| **Doctor** | `DOC042`  | password123 | Dr. Siya Verma |
| **Nurse** | `NUR001`  | password123 | Nurse Anjali |
| **Patient** | `PAT1001` | password123 | Riya Sharma |

## 🛡️ Blockchain Security Architecture
The platform features a custom-built `MedAIBlockchain` ledger. Whenever patient vitals are logged, a new cryptographically secured block linked to the previous block's hash is generated. The `/api/patients` endpoint automatically validates the whole chain to ensure no historical records within `blockchain_ledger.db` have been tampered with.
