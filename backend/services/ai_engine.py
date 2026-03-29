def get_ai_advice(data):
    score = data.get("health_score", 50)
    risk = data.get("risk", "medium")
    age = data.get("age", 30)
    income = data.get("income", 0)
    expenses = data.get("expenses", 0)
    savings = income - expenses

    advice = []

    # 🛑 Emergency fund check
    if savings <= 0:
        advice.append("⚠️ Your expenses exceed income. Cut costs immediately.")
    elif savings < income * 0.2:
        advice.append("⚠️ Build an emergency fund (3-6 months expenses).")

    # 💰 Health score based advice
    if score > 80:
        if risk == "high":
            advice.append("🚀 Invest in equities, startups, and high-growth assets.")
        elif risk == "medium":
            advice.append("📈 Diversify into equity + mutual funds.")
        else:
            advice.append("🏦 Focus on bonds, FDs, and low-risk assets.")

    elif score > 60:
        advice.append("📊 Increase SIPs and optimize your expenses.")
        if risk == "high":
            advice.append("⚡ Allocate a small portion to high-risk assets.")

    else:
        advice.append("🛑 Focus on saving and building financial stability first.")
        advice.append("💡 Avoid risky investments for now.")

    # 🎯 Age-based strategy
    if age < 30:
        advice.append("⏳ You have time—focus on aggressive growth investments.")
    elif age < 45:
        advice.append("⚖️ Balance between growth and stability.")
    else:
        advice.append("🛡️ Shift towards capital protection and passive income.")

    # 📈 Savings utilization
    if savings > 0:
        invest_ratio = savings / income if income > 0 else 0
        if invest_ratio > 0.4:
            advice.append("🔥 Great! You're saving aggressively—consider wealth compounding strategies.")
        elif invest_ratio > 0.2:
            advice.append("👍 Good savings rate. Keep increasing SIPs gradually.")
        else:
            advice.append("📉 Try to increase your savings rate to at least 20%.")

    return {
        "summary": "AI Financial Advice Generated",
        "advice": advice
    }