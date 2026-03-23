from fastapi import APIRouter, Query, HTTPException
from database.supabase_client import get_user_sessions, get_session_by_id

router = APIRouter()

@router.get("/history")
async def get_history(
    user_id: str = Query(...),
    limit: int = Query(10),
    offset: int = Query(0)
):
    try:
        sessions = await get_user_sessions(user_id, limit, offset)
        return sessions
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/session/{session_id}")
async def get_session(session_id: str):
    try:
        session = await get_session_by_id(session_id)
        if not session:
            raise HTTPException(status_code=404, detail="Session not found")
        return session
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
