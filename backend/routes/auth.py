from fastapi import APIRouter, HTTPException
from database.db import get_db
import hashlib

router = APIRouter()

def hash_pass(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

@router.post("/register")
def register(data: dict):
    name = data.get("name", "User")
    email = data.get("email")
    password = data.get("password")
    
    if not email or not password:
        raise HTTPException(status_code=400, detail="Missing email or password")
        
    hashed = hash_pass(password)
    with get_db() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (name, email, hashed_password) VALUES (?, ?, ?)", (name, email, hashed))
            conn.commit()
            user_id = cursor.lastrowid
            return {"status": "success", "user": {"id": user_id, "name": name, "email": email}}
        except Exception as e:
            raise HTTPException(status_code=400, detail="User with this email already exists.")

@router.post("/login")
def login(data: dict):
    email = data.get("email")
    password = data.get("password")
    if not email or not password:
        raise HTTPException(status_code=400, detail="Missing email or password")
        
    hashed = hash_pass(password)
    
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, email FROM users WHERE email=? AND hashed_password=?", (email, hashed))
        user = cursor.fetchone()
        
        if user:
            return {"status": "success", "user": {"id": user[0], "name": user[1], "email": user[2]}}
        else:
            raise HTTPException(status_code=401, detail="Invalid credentials")
