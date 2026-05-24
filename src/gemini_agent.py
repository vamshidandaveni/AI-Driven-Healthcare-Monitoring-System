def explain_health(vitals, risk_level):
    """
    Dynamic rule-based health explanation.
    This updates EVERY time vitals change.
    Gemini is NOT used for continuous monitoring.
    """

    messages = []

    # Risk explanation
    messages.append(f"Your current health risk level is {risk_level}.")

    # Oxygen risk
    if vitals["spo2"] < 94:
        messages.append("Your oxygen level is slightly low, which may cause tiredness or breathing discomfort.")

    # Heart stress
    if vitals["heart_rate"] > 100:
        messages.append("Your heart rate is elevated, indicating possible physical stress.")

    # Sleep & fatigue
    if vitals["sleep_hours"] < 6:
        messages.append("Your sleep duration is low, which can lead to fatigue and reduced recovery.")

    # Dehydration / inactivity
    if vitals["steps"] < 3000:
        messages.append("Low physical activity may indicate dehydration or low energy levels.")

    # Prevention advice
    messages.append(
        "Please drink enough water, rest adequately, avoid overexertion, and monitor your vitals regularly."
    )

    return " ".join(messages)
