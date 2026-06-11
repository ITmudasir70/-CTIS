def calculate_triage(vitals):

    score = 0
    reasons = []

    # Oxygen level
    if vitals["spo2"] < 92:
        score += 40
        reasons.append("Low Oxygen Level")

    # Heart rate
    if vitals["heart_rate"] > 120:
        score += 25
        reasons.append("High Heart Rate")

    if vitals["heart_rate"] < 50:
        score += 30
        reasons.append("Low Heart Rate")

    # Blood pressure
    if vitals["bp_sys"] > 160:
        score += 20
        reasons.append("High Blood Pressure")

    if vitals["bp_sys"] < 90:
        score += 25
        reasons.append("Low Blood Pressure")

    # Temperature
    if vitals["temperature"] > 39:
        score += 15
        reasons.append("High Fever")

    # Final Classification
    if score >= 70:
        status = "EMERGENCY"

    elif score >= 40:
        status = "HIGH RISK"

    elif score >= 20:
        status = "LOW RISK"

    else:
        status = "NORMAL"

    return {
        "score": score,
        "status": status,
        "reasons": reasons
    }