from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from ..db import get_conn
from ..banner import WARNING_BANNER

router = APIRouter(prefix="/blog", tags=["blog"])

@router.post("/comments")
def add_comment(user_id: int, post_id: int, body: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: stored XSS demo.
    conn = get_conn()
    conn.execute("INSERT INTO comments(user_id,post_id,body) VALUES(?,?,?)", (user_id, post_id, body))
    conn.commit()
    return {"warning": WARNING_BANNER, "status": "commented"}

@router.get("/comments", response_class=HTMLResponse)
def comments():
    conn = get_conn()
    rows = conn.execute("SELECT body FROM comments").fetchall()
    html = "<h1>" + WARNING_BANNER + "</h1>" + "".join([r["body"] for r in rows])
    return html
