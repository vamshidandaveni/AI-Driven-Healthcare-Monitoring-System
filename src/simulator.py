import random

def simulate_smartwatch_data():
    return {
        "heart_rate": random.randint(60, 120),
        "spo2": random.randint(90, 99),
        "steps": random.randint(1000, 8000),
        "sleep_hours": round(random.uniform(4, 8), 1)
    }
