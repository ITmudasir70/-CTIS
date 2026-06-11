from flask import Blueprint, jsonify
from utils.db import mysql

dashboard_bp = Blueprint("dashboard_bp", __name__)

# GET ALL PATIENTS
@dashboard_bp.route('/patients', methods=['GET'])
def get_patients():

    cur = mysql.connection.cursor()

    cur.execute("SELECT patient_id, name, triage_status FROM patients")

    data = cur.fetchall()

    cur.close()

    patients = []

    for row in data:
        patients.append({
            "id": row[0],
            "name": row[1],
            "risk": row[2]
        })

    return jsonify(patients)


# GET ALERTS
@dashboard_bp.route('/alerts', methods=['GET'])
def get_alerts():

    cur = mysql.connection.cursor()

    cur.execute("SELECT message FROM alerts ORDER BY alert_id DESC LIMIT 10")

    data = cur.fetchall()

    cur.close()

    alerts = [row[0] for row in data]

    return jsonify(alerts)



   