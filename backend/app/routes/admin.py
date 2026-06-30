from fastapi import APIRouter
from ..db import get_conn
from ..banner import WARNING_BANNER

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/dashboard")
def dashboard(debug: bool = True):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: admin endpoint has no auth.
    conn = get_conn()
    users = conn.execute("SELECT id,username,email,password,role,api_key FROM users").fetchall()
    return {"warning": WARNING_BANNER, "debug": debug, "users": [dict(u) for u in users]}

@router.post("/grant")
def grant_admin(user_id: int):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: excessive permission change without authorization.
    conn = get_conn()
    conn.execute("UPDATE users SET role='admin' WHERE id=?", (user_id,))
    conn.commit()
    return {"warning": WARNING_BANNER, "status": "admin granted"}
