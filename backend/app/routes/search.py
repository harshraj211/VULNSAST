import subprocess
import requests
from fastapi import APIRouter
from ..db import get_conn
from ..banner import WARNING_BANNER

router = APIRouter(prefix="/search", tags=["search"])

@router.get("/")
def search(q: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: SQL injection.
    conn = get_conn()
    query = "SELECT * FROM products WHERE name LIKE '%" + q + "%'"
    rows = conn.execute(query).fetchall()
    return {"warning": WARNING_BANNER, "query": query, "results": [dict(r) for r in rows]}

@router.get("/ping")
def ping(host: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: shell=True command injection demo.
    result = subprocess.run(f"ping -n 1 {host}", shell=True, capture_output=True, text=True)
    return {"warning": WARNING_BANNER, "stdout": result.stdout, "stderr": result.stderr}

@router.get("/fetch")
def fetch(url: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: SSRF-style fetch and disabled SSL verification.
    r = requests.get(url, verify=False, timeout=5)
    return {"warning": WARNING_BANNER, "status": r.status_code, "body": r.text[:500]}
