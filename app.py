from flask import Flask, jsonify, render_template
import os

# Import project modules
from src.simulator import simulate_smartwatch_data
from src.model_loader import predict_risk
from src.risk_engine import interpret_risk
from src.recommendations import generate_recommendations
from src.gemini_agent import explain_health

# Create Flask app
app = Flask(__name__)

# -------------------------------
# Home Route
# -------------------------------
@app.route("/")
def home():
    # Default landing page → Login UI
    return render_template("login.html")


# -------------------------------
# Live Dashboard Route
# -------------------------------
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

# -------------------------------
# Prediction API Route
# -------------------------------
@app.route("/predict")
def predict():
    # 1️⃣ Get smartwatch vitals (simulated)
    vitals = simulate_smartwatch_data()

    # 2️⃣ Prepare model input
    vitals_list = [
        vitals["heart_rate"],
        vitals["spo2"],
        vitals["steps"],
        vitals["sleep_hours"]
    ]

    # 3️⃣ Predict risk
    probability = predict_risk(vitals_list)

    # 4️⃣ Interpret risk
    risk_score, risk_level = interpret_risk(probability)

    # 5️⃣ Preventive suggestions
    suggestions = generate_recommendations(risk_level, vitals)

    # 6️⃣ Gemini explanation
    ai_explanation = explain_health(vitals, risk_level)

    # 7️⃣ Return API response
    return jsonify({
        "vitals": vitals,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "recommendations": suggestions,
        "ai_explanation": ai_explanation
    })

# -------------------------------
# App Runner (Local + Cloud Safe)
# -------------------------------
if __name__ == "__main__":

    # If running on Cloud Run → PORT is set (8080)
    # If running locally → default to 5000
    port = int(os.environ.get("PORT", 5000))

    print(f"Starting server on port {port}...")

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
