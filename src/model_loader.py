import random

def predict_risk(vitals):
    """
    Mock AI inference for local demo.
    Real TensorFlow model runs in Google Colab.
    """

    # Simulate realistic AI probability
    heart_rate, spo2, steps, sleep = vitals

    risk = 0.0

    if heart_rate > 100:
        risk += 0.3
    if spo2 < 94:
        risk += 0.3
    if sleep < 6:
        risk += 0.2
    if steps < 3000:
        risk += 0.2

    return min(risk, 1.0)
