def calculate_health_score(data):
    income = data.income
    savings = data.savings
    expenses = data.expenses

    savings_ratio = savings / income if income > 0 else 0
    expense_ratio = expenses / income if income > 0 else 1.0

    score = 0

    # Savings weight (40%)
    if savings_ratio > 0.3:
        score += 40
    elif savings_ratio > 0.2:
        score += 30
    else:
        score += 15

    # Expense control (30%)
    if expense_ratio < 0.5:
        score += 30
    elif expense_ratio < 0.7:
        score += 20
    else:
        score += 10

    # Emergency fund (30%)
    if savings >= expenses * 6:
        score += 30
    elif savings >= expenses * 3:
        score += 20
    else:
        score += 10

    return min(score, 100)


def fire_plan(data):
    monthly = data.monthly_expenses
    current = data.current_savings
    r = data.expected_return / 100

    target = monthly * 12 * 25  # FIRE rule

    yearly_investment = monthly * 3  # assumption

    years = 0
    corpus = current

    while corpus < target:
        corpus = corpus * (1 + r) + yearly_investment
        years += 1

    return {
        "fire_target": round(target, 2),
        "years_to_fire": years,
        "projected_corpus": round(corpus, 2)
    }