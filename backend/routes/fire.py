from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class FireInput(BaseModel):
    monthly_expenses: float
    current_savings: float
    expected_return: float

@router.post("/")
def calculate_fire(data: FireInput):
    annual_expenses = data.monthly_expenses * 12
    
    # FIRE rule (25x rule)
    fire_target = annual_expenses * 25
    
    # yearly investment growth (simple approx)
    yearly_investment = annual_expenses * 0.5  # assume 50% saving
    
    years = (fire_target - data.current_savings) / (yearly_investment + 1)
    
    return {
        "message": "FIRE plan calculated 🚀",
        "fire_target": round(fire_target, 2),
        "years_to_fire": round(max(years, 0), 1)
    }
