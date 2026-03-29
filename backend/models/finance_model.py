from pydantic import BaseModel, Field

class FinanceInput(BaseModel):
    income: float = Field(..., ge=0)
    savings: float = Field(..., ge=0)
    expenses: float = Field(..., ge=0)

class FIREInput(BaseModel):
    monthly_expenses: float = Field(..., ge=0)
    current_savings: float = Field(..., ge=0)
    expected_return: float = Field(default=10)