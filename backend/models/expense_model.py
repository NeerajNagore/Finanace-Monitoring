from pydantic import BaseModel
from typing import Optional

class ExpenseInput(BaseModel):
    category: str
    amount: float
    description: Optional[str] = ""
