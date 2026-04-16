from flask import Flask, render_template, jsonify, request, session, redirect, url_for
import threading
import webbrowser
from blockchain import MedAIBlockchain

app = Flask(__name__)
app.secret_key = 'medai_pro_secret_key'

# Initialize the Real-World Blockchain Ledger
blockchain = MedAIBlockchain()

# Seed the blockchain with our Real-World (Indian) data instead of relying on frontend JS
seed_patients = [
  {'id':'PAT1001', 'name':'Riya Sharma', 'age':45, 'blood':'A+', 'doctor':'Dr. Siya Verma', 'status':'stable', 'condition':'Diabetes Type II', 'phone':'(512)555-0121', 'email':'riya@email.in', 'admitted':'2024-10-12', 'ward':'3B', 'hr':78, 'bp':'118/76', 'spo2':98, 'temp':36.7},
  {'id':'PAT1002', 'name':'Vikram Singh', 'age':62, 'blood':'B-', 'doctor':'Dr. Siya Verma', 'status':'critical', 'condition':'Cardiac Arrhythmia', 'phone':'(512)555-0134', 'email':'vikram@email.in', 'admitted':'2024-11-02', 'ward':'ICU', 'hr':112, 'bp':'155/95', 'spo2':91, 'temp':38.2},
  {'id':'PAT1003', 'name':'Anya Patel', 'age':38, 'blood':'O+', 'doctor':'Dr. Priya Nair', 'status':'monitoring', 'condition':'Pneumonia', 'phone':'(512)555-0156', 'email':'anya@email.in', 'admitted':'2024-11-15', 'ward':'2A', 'hr':88, 'bp':'128/82', 'spo2':94, 'temp':37.8},
  {'id':'PAT1058', 'name':'Rahul Kumar', 'age':39, 'blood':'O+', 'doctor':'Dr. Siya Verma', 'status':'stable', 'condition':'Hypertension', 'phone':'(512)555-0189', 'email':'rahul@medaipro.in', 'admitted':'2023-01-10', 'ward':'Outpatient', 'hr':72, 'bp':'128/84', 'spo2':99, 'temp':36.5},
  {'id':'PAT1004', 'name':'Divya Joshi', 'age':55, 'blood':'AB+', 'doctor':'Dr. Rohit Sharma', 'status':'recovered', 'condition':'Appendicitis', 'phone':'(512)555-0199', 'email':'divya@email.in', 'admitted':'2024-09-30', 'ward':'1C', 'hr':68, 'bp':'115/72', 'spo2':99, 'temp':36.4}
]

for p in seed_patients:
    blockchain.add_patient_record(p)

CREDENTIALS = {
    'ADM101': {'password': 'password123', 'role': 'Admin', 'name': 'Rohan (Admin)'},
    'DOC042': {'password': 'password123', 'role': 'Doctor', 'name': 'Dr. Siya Verma'},
    'NUR001': {'password': 'password123', 'role': 'Nurse', 'name': 'Nurse Anjali'},
    'PAT1001': {'password': 'password123', 'role': 'Patient', 'name': 'Riya Sharma'},
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        user_id = request.form.get('user_id')
        password = request.form.get('password')
        
        user = CREDENTIALS.get(user_id)
        if user and user['password'] == password:
            session['user_id'] = user_id
            session['role'] = user['role']
            session['name'] = user['name']
            return redirect(url_for(f"{user['role'].lower()}_dashboard"))
        else:
            return render_template('login.html', error="Invalid User ID or Password. Please try again.")
            
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

def check_auth(role):
    if 'user_id' not in session:
        return False
    if session.get('role') != role:
        return False
    return True

@app.route('/admin')
def admin_dashboard():
    if not check_auth('Admin'):
        return redirect(url_for('login'))
    return render_template('admin.html', user_name=session.get('name'))

@app.route('/doctor')
def doctor_dashboard():
    if not check_auth('Doctor'):
        return redirect(url_for('login'))
    return render_template('doctor.html', user_name=session.get('name'))

@app.route('/nurse')
def nurse_dashboard():
    if not check_auth('Nurse'):
        return redirect(url_for('login'))
    return render_template('nurse.html', user_name=session.get('name'))

@app.route('/patient')
def patient_dashboard():
    if not check_auth('Patient'):
        return redirect(url_for('login'))
    return render_template('patient.html', user_name=session.get('name'))

@app.route('/api/patients', methods=['GET'])
def get_patients():
    # Real-World data fetch: Returns decrypted blockchain data securely and validates chain
    is_secure = blockchain.is_chain_valid()
    patients = blockchain.get_all_patients()
    return jsonify({
        "secure": is_secure,
        "total_blocks": len(blockchain.chain),
        "data": patients
    })

@app.route('/api/patients', methods=['POST'])
def add_patient():
    new_patient = request.json
    # Adds a new patient securely into the SHA-256 block structure
    block = blockchain.add_patient_record(new_patient)
    return jsonify({"success": True, "hash": block.hash}), 201

@app.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"success": False, "error": "No file"}), 400
    f = request.files['file']
    # Pseudo-web3 storage hashing for security simulation
    filename_hash = blockchain.add_patient_record({"doc": f.filename}).hash
    return jsonify({"success": True, "filename": filename_hash}), 200

if __name__ == '__main__':
    threading.Timer(1.5, lambda: webbrowser.open('http://127.0.0.1:5000')).start()
    app.run(host='0.0.0.0', port=5000, debug=True)