from fastapi import APIRouter
from pydantic import BaseModel
from agents.orchestrator import Orchestrator
from database.supabase_client import save_session

router = APIRouter()

class AnalyzeRequest(BaseModel):
    code: str
    language: str
    mode: str = "normal"
    user_id: str = "demo-user"

@router.post("/analyze")
async def analyze_code(request: AnalyzeRequest):
    orchestrator = Orchestrator()
    result = await orchestrator.analyze(request.code, request.language, request.mode)

    # Persist to Supabase (non-blocking — ignore errors so analysis still returns)
    try:
        session_id = await save_session(request.user_id, request.code, request.language, result)
        result["session_id"] = session_id
    except Exception as e:
        print(f"[DB] save_session failed: {e}")
        result["session_id"] = None

    return result
