from fastapi import APIRouter
from models.portfolio_model import PortfolioInput, Asset
from services.portfolio_engine import analyze_portfolio
from database.db import conn, cursor

router = APIRouter()

@router.post("/portfolio")
def portfolio(data: PortfolioInput):
    return analyze_portfolio(data)

@router.post("/portfolio/save")
def save_investment(asset: Asset):
    try:
        cursor.execute("INSERT INTO investments (asset_name, invested_amount, current_value) VALUES (?, ?, ?)",
                       (asset.name, asset.invested, asset.current))
        conn.commit()
        return {"message": "Investment saved successfully", "id": cursor.lastrowid}
    except Exception as e:
        return {"error": str(e)}

@router.get("/portfolio/saved")
def get_saved_investments():
    try:
        cursor.execute("SELECT id, asset_name, invested_amount, current_value, date FROM investments ORDER BY date DESC")
        rows = cursor.fetchall()
        investments = [{"id": r[0], "name": r[1], "invested": r[2], "current": r[3], "date": r[4]} for r in rows]
        return investments
    except Exception as e:
        return {"error": str(e)}