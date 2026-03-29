import json

def calculate_tax_optimization(context: dict) -> dict:
    """Tool to calculate tax deductions based on income."""
    income = float(context.get("monthly_income", 0)) * 12
    if income <= 0:
        return {"error": "Income is 0. Cannot optimize taxes."}
    
    # Simple tax bracket simulation
    tax_rate = 0.1 if income < 50000 else 0.2 if income < 100000 else 0.3
    estimated_tax = income * tax_rate
    
    # Potential deductions
    max_401k = min(income * 0.15, 22500) 
    max_hsa = 3850 if income > 40000 else 0
    
    new_taxable_income = income - max_401k - max_hsa
    new_tax = new_taxable_income * tax_rate
    tax_saved = estimated_tax - new_tax
    
    return {
        "tool_name": "Tax Optimizer",
        "current_estimated_tax": round(estimated_tax, 2),
        "suggested_401k_contribution": round(max_401k, 2),
        "suggested_hsa_contribution": round(max_hsa, 2),
        "estimated_tax_savings": round(tax_saved, 2)
    }

def project_fire_timeline(context: dict) -> dict:
    """Tool to calculate FIRE (Financial Independence, Retire Early)."""
    income = float(context.get("monthly_income", 0))
    expenses = float(context.get("monthly_expenses", 0))
    net_worth = float(context.get("net_worth", 0))
    
    if expenses <= 0:
        return {"error": "Please log some expenses to calculate your FIRE number."}
        
    annual_expenses = expenses * 12
    fire_number = annual_expenses * 25 # 4% rule
    
    savings_per_month = income - expenses
    if savings_per_month <= 0:
        return {"error": "You are not saving money! FIRE is impossible currently."}
        
    # Assume 7% average annual return
    months_to_fire = 0
    current_portfolio = net_worth
    
    while current_portfolio < fire_number and months_to_fire < (60 * 12):
        current_portfolio += savings_per_month
        current_portfolio *= (1 + 0.07/12)
        months_to_fire += 1
        
    return {
        "tool_name": "FIRE Calculator",
        "fire_target": round(fire_number, 2),
        "current_net_worth": round(net_worth, 2),
        "monthly_savings": round(savings_per_month, 2),
        "years_until_fire": round(months_to_fire / 12, 1)
    }

def diagnose_spending(context: dict) -> dict:
    """Tool to analyze spending behaviors."""
    expenses = float(context.get("monthly_expenses", 0))
    income = float(context.get("monthly_income", 0))
    
    if income == 0:
        return {"error": "No income defined to measure spending ratio."}
        
    expense_ratio = (expenses / income) * 100
    
    status = "Healthy"
    if expense_ratio > 80:
        status = "Critical (Overspending)"
    elif expense_ratio > 60:
        status = "Warning (High spending)"
        
    return {
        "tool_name": "Spending Diagnoser",
        "monthly_expenses": round(expenses, 2),
        "expense_to_income_ratio": f"{round(expense_ratio, 1)}%",
        "financial_status": status,
        "recommendation": "Cut discretionary spending." if expense_ratio > 60 else "Great budgeting!"
    }
    
def analyze_portfolio(context: dict) -> dict:
    """Tool to check net worth limits and prompt investment strategies."""
    net_worth = float(context.get("net_worth", 0))
    
    if net_worth < 10000:
        strategy = "Focus on building a $10k emergency fund using high-yield savings (HYSA)."
    elif net_worth < 100000:
        strategy = "Max out tax-advantaged accounts (Roth IRA and 401k) using S&P 500 Index Funds."
    else:
        strategy = "Diversify into real estate (REITs), international equities, and potentially crypto."
        
    return {
        "tool_name": "Portfolio Strategizer",
        "current_wealth": round(net_worth, 2),
        "recommended_action": strategy
    }
