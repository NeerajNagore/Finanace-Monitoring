from fastapi import APIRouter
from services.tax_engine import calculate_tax

router = APIRouter()

@router.post("/tax")
def tax(data: dict):
    return calculate_tax(data)