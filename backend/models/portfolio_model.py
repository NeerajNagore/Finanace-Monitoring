from pydantic import BaseModel
from typing import List

class Asset(BaseModel):
    name: str
    invested: float
    current: float

class PortfolioInput(BaseModel):
    assets: List[Asset]