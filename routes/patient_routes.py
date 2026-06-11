from flask import Blueprint, request, jsonify
from utils.db import mysql
from services.triage_engine import calculate_triage

patient_bp = Blueprint('patient_bp', __name__)


# ==============================
# REGISTER NEW PATIENT
# ==============================
@patient_bp.route('/register-patient', methods=['POST'])
def register_patient():

    data = request.get_json()

    # Patient Information
    name = data['name']
    age = data['age']
    gender = data['gender']

    # Vitals
    vitals = {
        "heart_rate": data['heart_rate'],
        "bp_sys": data['bp_sys'],
        "spo2": data['spo2'],
        "temperature": data['temperature']
    }

    # AI TRIAGE ENGINE
    triage_result = calculate_triage(vitals)

    triage_status = triage_result['status']

    # Database Insert
    cur = mysql.connection.cursor()

    query = """
        INSERT INTO patients
        (name, age, gender, triage_status, current_risk_level)

        VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        name,
        age,
        gender,
        triage_status,
        triage_status
    )

    cur.execute(query, values)

    mysql.connection.commit()

    patient_id = cur.lastrowid

    cur.close()

    return jsonify({
        "message": "Patient Registered Successfully",
        "patient_id": patient_id,
        "triage_result": triage_result
    })