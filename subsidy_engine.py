# subsidy_engine.py

def suggest_subsidies(income, age, occupation):

    suggestions = []

    # PM-Kisan
    if occupation.lower() == "farmer" and income <= 600000:
        suggestions.append("PM-Kisan – ₹6,000 per year support")

    # PMAY
    if income <= 300000:
        suggestions.append("PMAY – Housing subsidy benefit")

    # PM-JAY
    if income <= 500000:
        suggestions.append("PM-JAY – ₹5 lakh health insurance coverage")

    # Atal Pension Yojana
    if 18 <= age <= 40:
        suggestions.append("Atal Pension Yojana – Guaranteed pension after 60")

    return suggestions