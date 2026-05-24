def generate_recommendations(level, vitals):
    tips = []

    if vitals["heart_rate"] > 100:
        tips.append("Reduce physical activity and rest.")

    if vitals["spo2"] < 94:
        tips.append("Practice deep breathing and avoid exertion.")

    if vitals["sleep_hours"] < 6:
        tips.append("Improve sleep duration to 7–8 hours.")

    if level == "HIGH":
        tips.append("Consider consulting a healthcare professional.")

    return tips
