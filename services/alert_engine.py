def generate_alert(risk_data, patient_id):

    risk_level = risk_data["risk_level"]
    reasons = risk_data["reasons"]

    # =========================
    # CRITICAL CONDITION
    # =========================
    if risk_level == "CRITICAL":
        return {
            "patient_id": patient_id,
            "alert_type": "EMERGENCY",
            "priority": "HIGHEST",
            "message": "Immediate doctor intervention required",
            "details": reasons
        }

    # =========================
    # HIGH RISK
    # =========================
    elif risk_level == "HIGH":
        return {
            "patient_id": patient_id,
            "alert_type": "URGENT",
            "priority": "HIGH",
            "message": "Patient condition is worsening, continuous monitoring required",
            "details": reasons
        }

    # =========================
    # MEDIUM RISK
    # =========================
    elif risk_level == "MEDIUM":
        return {
            "patient_id": patient_id,
            "alert_type": "WARNING",
            "priority": "MEDIUM",
            "message": "Patient needs regular monitoring",
            "details": reasons
        }

    # =========================
    # STABLE
    # =========================
    else:
        return {
            "patient_id": patient_id,
            "alert_type": "NORMAL",
            "priority": "LOW",
            "message": "Patient is stable",
            "details": reasons
        }