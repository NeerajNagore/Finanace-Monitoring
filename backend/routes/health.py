from fastapi import APIRouter
from models.finance_model import FinanceInput
from services.finance_engine import calculate_health_score

router = APIRouter()

@router.post("/health-score")
def health_score(data: FinanceInput):
    score = calculate_health_score(data)
    return {"health_score": score}