import time
import requests

# URL of your local Flask API
API_URL = "http://127.0.0.1:5000/predict"

print("Starting continuous health monitoring...")
print("Press CTRL + C to stop\n")

while True:
    try:
        response = requests.get(API_URL)
        data = response.json()

        print("📊 Vitals:", data["vitals"])
        print("🚨 Risk Level:", data["risk_level"], "| Score:", data["risk_score"])
        print("🧠 AI Explanation:", data["ai_explanation"])
        print("-" * 60)

    except Exception as e:
        print("⚠️ Error reading health data:", e)

    # 🔹 TIME INTERVAL (VERY IMPORTANT)
    time.sleep(5)  # ← 5 seconds continuous monitoring
