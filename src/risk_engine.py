def interpret_risk(probability):
    """
    Convert probability into human-readable risk
    """

    risk_score = int(probability * 100)

    if risk_score < 30:
        level = "LOW"
    elif risk_score < 70:
        level = "MODERATE"
    else:
        level = "HIGH"

    return risk_score, level
