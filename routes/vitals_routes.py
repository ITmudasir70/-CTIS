from flask import Blueprint, jsonify
from utils.db import mysql

vitals_bp = Blueprint('vitals_bp', __name__)


@vitals_bp.route('/vitals')
def get_vitals():

    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT patient_id, heart_rate, bp_sys, spo2, temperature
        FROM vitals_log
        ORDER BY recorded_at DESC
        LIMIT 10
    """)

    rows = cur.fetchall()

    vitals = []

    for row in rows:
        vitals.append({
            "patient_id": row[0],
            "heart_rate": row[1],
            "bp_sys": row[2],
            "spo2": row[3],
            "temperature": row[4]
        })

    cur.close()
    return jsonify(vitals)