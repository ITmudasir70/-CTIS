from flask import Flask, render_template, jsonify

app = Flask(__name__)

# =========================
# FRONTEND
# =========================
@app.route("/")
def home():
    return render_template("index.html")


# =========================
# ICU PATIENT DATABASE
# =========================
patients = {
    1: {
        "id": 1,
        "name": "Ali Khan",
        "heart_rate": 130,
        "bp_sys": 170,
        "spo2": 85,
        "temperature": 39.5
    },
    2: {
        "id": 2,
        "name": "Sara Ahmed",
        "heart_rate": 110,
        "bp_sys": 150,
        "spo2": 92,
        "temperature": 38.2
    }
}


# =========================
# AI ENGINE
# =========================
def ai_engine(p):
    score = 0

    if p["spo2"] < 92:
        score += 40
    if p["heart_rate"] > 120:
        score += 25
    if p["bp_sys"] > 160:
        score += 20
    if p["temperature"] > 39:
        score += 15

    if score >= 70:
        risk = "EMERGENCY"
    elif score >= 40:
        risk = "HIGH"
    elif score >= 20:
        risk = "MEDIUM"
    else:
        risk = "STABLE"

    if p["spo2"] < 90:
        trend = "WORSENING"
    elif p["heart_rate"] < 100 and p["spo2"] >= 95:
        trend = "IMPROVING"
    else:
        trend = "STABLE"

    return {
        "risk_score": score,
        "risk_level": risk,
        "trend": trend
    }


# =========================
# VITALS API
# =========================
@app.route("/vitals/<int:patient_id>")
def vitals(patient_id):
    p = patients.get(patient_id)

    if not p:
        return jsonify({"error": "Patient not found"}), 404

    return jsonify({**p, **ai_engine(p)})


# =========================
# LIVE ICU PATIENT
# =========================
@app.route("/live")
def live():
    critical = max(patients.values(), key=lambda p: ai_engine(p)["risk_score"])
    return jsonify({**critical, **ai_engine(critical)})


# =========================
# PATIENT LIST
# =========================
@app.route("/patients")
def get_patients():
    return jsonify([
        {
            "id": pid,
            "name": p["name"],
            "risk_level": ai_engine(p)["risk_level"]
        }
        for pid, p in patients.items()
    ])


# =========================
# ALERTS
# =========================
@app.route("/alerts")
def alerts():
    return jsonify([
        "🚨 ICU Monitoring Active",
        "🧑‍⚕️ Doctor Attention Required"
    ])


# =========================
# TEST
# =========================
@app.route("/test")
def test():
    return jsonify({"message": "CTIS Running Successfully"})


if __name__ == "__main__":
    app.run(debug=True)