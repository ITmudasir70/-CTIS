def calculate_risk(vitals):

    score = 0
    reasons = []

    # =========================
    # OXYGEN LEVEL (CRITICAL)
    # =========================
    if vitals.get("spo2", 100) < 92: 
        score += 40
        reasons.append("Low Oxygen Level")

    # =========================
    # HEART RATE
    # =========================
    if vitals["heart_rate"] > 120:
        score += 25
        reasons.append("High Heart Rate")

    if vitals["heart_rate"] < 50:
        score += 30
        reasons.append("Low Heart Rate")

    # =========================
    # BLOOD PRESSURE
    # =========================
    if vitals["bp_sys"] > 160:
        score += 20
        reasons.append("High Blood Pressure")

    if vitals["bp_sys"] < 90:
        score += 25
        reasons.append("Low Blood Pressure")

    # =========================
    # TEMPERATURE
    # =========================
    if vitals["temperature"] > 39:
        score += 15
        reasons.append("High Fever")

    # =========================
    # FINAL RISK CLASSIFICATION
    # =========================
    if score >= 70:
        risk_level = "CRITICAL"

    elif score >= 40:
        risk_level = "HIGH"

    elif score >= 20:
        risk_level = "MEDIUM"

    else:
        risk_level = "STABLE"

    return {
        "risk_score": score,
        "risk_level": risk_level,
        "reasons": reasons
    }