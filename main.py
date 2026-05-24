from src.model_loader import predict_risk
from src.risk_engine import interpret_risk
from src.recommendations import generate_recommendations
from src.simulator import simulate_smartwatch_data
import time

print("🩺 AI-Driven Personal Healthcare Risk Predictor\n")

while True:
    vitals = simulate_smartwatch_data()

    vitals_list = [
        vitals["heart_rate"],
        vitals["spo2"],
        vitals["steps"],
        vitals["sleep_hours"]
    ]

    probability = predict_risk(vitals_list)
    score, level = interpret_risk(probability)
    tips = generate_recommendations(level, vitals)

    print("📊 Smartwatch Data:", vitals)
    print(f"🚨 Risk Score: {score}/100 | Risk Level: {level}")

    print("🛡 Preventive Suggestions:")
    for t in tips:
        print(" -", t)

    print("-" * 50)
    time.sleep(5)
