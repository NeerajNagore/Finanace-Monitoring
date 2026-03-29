from fastapi import FastAPI
from routes import health, ai, portfolio, tax, fire, expenses, auth
from fastapi.middleware.cors import CORSMiddleware

# app = FastAPI()
app = FastAPI(
    title="AI Money Mentor",
    version="1.0.0",
    description="Autonomous AI Financial Advisor"
)
# CORS (Frontend connect ke liye)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(health.router, prefix="/api", tags=["Health"])
app.include_router(ai.router, prefix="/api", tags=["AI"])
app.include_router(portfolio.router, prefix="/api", tags=["Portfolio"])
app.include_router(tax.router, prefix="/api", tags=["Tax"])
app.include_router(fire.router, prefix="/api/fire")
app.include_router(expenses.router, prefix="/api/expenses", tags=["Expenses"])
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])

@app.get("/")
def root():
    return {"message": "🚀 AI Money Mentor Running"}