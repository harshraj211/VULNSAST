from fastapi import APIRouter
from ..db import get_conn
from ..banner import WARNING_BANNER

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/{user_id}")
def profile(user_id: int):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: IDOR profile access.
    conn = get_conn()
    row = conn.execute("SELECT id,username,email,role,bio,api_key FROM users WHERE id = ?", (user_id,)).fetchone()
    return {"warning": WARNING_BANNER, "user": dict(row) if row else None}

@router.post("/{user_id}")
def update_profile(user_id: int, bio: str, role: str = "user"):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: mass assignment lets users set role.
    conn = get_conn()
    conn.execute("UPDATE users SET bio=?, role=? WHERE id=?", (bio, role, user_id))
    conn.commit()
    return {"warning": WARNING_BANNER, "status": "updated"}
