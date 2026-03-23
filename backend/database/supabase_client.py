import os
from supabase import create_client

_supabase = None

def get_client():
    global _supabase
    if _supabase is None:
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_KEY")
        if not url or not key:
            raise RuntimeError("SUPABASE_URL and SUPABASE_KEY must be set in .env")
        _supabase = create_client(url, key)
    return _supabase

async def save_session(user_id: str, code: str, language: str, analysis: dict):
    db = get_client()

    session_res = db.table("code_sessions").insert({
        "user_id": user_id,
        "code_text": code,
        "language": language
    }).execute()

    if not session_res.data:
        raise Exception("Failed to insert code_session")

    session_id = session_res.data[0]["id"]

    db.table("diagrams").insert({
        "session_id": session_id,
        "diagram_json": analysis.get("diagram", {})
    }).execute()

    db.table("explanations").insert({
        "session_id": session_id,
        "summary_text": analysis.get("explanation", ""),
        "dry_run_json": analysis.get("dry_run", []),
        "complexity": analysis.get("complexity", {}),
        "improvements": analysis.get("improvements", [])
    }).execute()

    return session_id

async def get_user_sessions(user_id: str, limit: int = 10, offset: int = 0):
    db = get_client()
    result = db.table("code_sessions") \
        .select("id, user_id, code_text, language, created_at") \
        .eq("user_id", user_id) \
        .order("created_at", desc=True) \
        .limit(limit) \
        .offset(offset) \
        .execute()
    return result.data or []

async def get_session_by_id(session_id: str):
    db = get_client()
    session = db.table("code_sessions").select("*").eq("id", session_id).execute()
    if not session.data:
        return None
    diagram = db.table("diagrams").select("*").eq("session_id", session_id).execute()
    explanation = db.table("explanations").select("*").eq("session_id", session_id).execute()
    return {
        **session.data[0],
        "diagram": diagram.data[0] if diagram.data else None,
        "explanation": explanation.data[0] if explanation.data else None
    }
