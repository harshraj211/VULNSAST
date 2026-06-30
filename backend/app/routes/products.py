from fastapi import APIRouter
from ..db import get_conn
from ..banner import WARNING_BANNER

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/")
def list_products():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM products").fetchall()
    return {"warning": WARNING_BANNER, "products": [dict(r) for r in rows]}

@router.post("/")
def create_product(name: str, description: str, price: float, owner_id: int = 1):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: no authorization check.
    conn = get_conn()
    conn.execute("INSERT INTO products(name,description,price,owner_id) VALUES(?,?,?,?)", (name, description, price, owner_id))
    conn.commit()
    return {"warning": WARNING_BANNER, "status": "created"}

@router.get("/raw/{product_id}")
def raw_product(product_id: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: SQL injection by string formatting.
    conn = get_conn()
    query = f"SELECT * FROM products WHERE id = {product_id}"
    rows = conn.execute(query).fetchall()
    return {"warning": WARNING_BANNER, "query": query, "rows": [dict(r) for r in rows]}
