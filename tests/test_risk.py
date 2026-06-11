from services.risk_engine import calculate_risk

sample = {
    "heart_rate": 130,
    "bp_sys": 170,
    "spo2": 85,
    "temperature": 39.2
}

result = calculate_risk(sample)
print("Risk Output:", result)