from fastapi import APIRouter
from ..db import get_conn
from ..banner import WARNING_BANNER

router = APIRouter(prefix="/cart", tags=["cart"])

@router.post("/add")
def add_to_cart(user_id: int, product_id: int, quantity: int = 1):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: IDOR; caller supplies arbitrary user_id.
    conn = get_conn()
    conn.execute("INSERT INTO carts(user_id,product_id,quantity) VALUES(?,?,?)", (user_id, product_id, quantity))
    conn.commit()
    return {"warning": WARNING_BANNER, "status": "added"}

@router.get("/{user_id}")
def get_cart(user_id: int):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: missing authorization check.
    conn = get_conn()
    rows = conn.execute("SELECT * FROM carts WHERE user_id = ?", (user_id,)).fetchall()
    return {"warning": WARNING_BANNER, "cart": [dict(r) for r in rows]}
