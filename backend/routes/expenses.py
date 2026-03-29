from fastapi import APIRouter
from database.db import conn, cursor
from models.expense_model import ExpenseInput

router = APIRouter()

@router.post("/")
def add_expense(expense: ExpenseInput):
    try:
        cursor.execute("INSERT INTO expenses (category, amount, description) VALUES (?, ?, ?)",
                       (expense.category, expense.amount, expense.description))
        conn.commit()
        return {"message": "Expense added successfully", "id": cursor.lastrowid}
    except Exception as e:
        return {"error": str(e)}

@router.get("/")
def get_expenses():
    try:
        cursor.execute("SELECT id, category, amount, description, date FROM expenses ORDER BY date DESC")
        rows = cursor.fetchall()
        expenses = [{"id": r[0], "category": r[1], "amount": r[2], "description": r[3], "date": r[4]} for r in rows]
        return expenses
    except Exception as e:
        return {"error": str(e)}
