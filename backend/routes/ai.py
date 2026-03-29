from fastapi import APIRouter
from services.ai_engine import get_ai_advice
from services.agent_core import FinanceAgent

router = APIRouter()
agent = FinanceAgent()

@router.post("/ai-advice")
def ai(data: dict):
    return {"advice": get_ai_advice(data)}

@router.post("/agent/chat")
def agent_chat_endpoint(payload: dict):
    """
    Receives {"prompt": "...", "context": {...}}
    and returns a structured Markdown agent response.
    """
    prompt = payload.get("prompt", "")
    context = payload.get("context", {})
    
    response_markdown = agent.process_message(prompt, context)
    return {"response": response_markdown}