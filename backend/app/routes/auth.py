import hashlib
import base64
import random
from fastapi import APIRouter, Response
from jose import jwt
from ..db import get_conn
from ..banner import WARNING_BANNER
from ..config import JWT_SECRET, ALGORITHM

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
def register(username: str, email: str, password: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: plaintext password storage example.
    conn = get_conn()
    conn.execute("INSERT INTO users(username,email,password,role) VALUES(?,?,?,?)", (username, email, password, "user"))
    conn.commit()
    return {"warning": WARNING_BANNER, "status": "registered"}

@router.post("/login")
def login(username: str, password: str, response: Response):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: weak hashes and direct string comparison for scanner testing.
    md5 = hashlib.md5(password.encode()).hexdigest()
    sha1 = hashlib.sha1(password.encode()).hexdigest()
    conn = get_conn()
    row = conn.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password)).fetchone()
    if not row:
        return {"warning": WARNING_BANNER, "error": "invalid", "debug_md5": md5, "debug_sha1": sha1}
    token = jwt.encode({"sub": username, "role": row["role"], "nonce": random.randint(1, 9999)}, JWT_SECRET, algorithm=ALGORITHM)
    response.set_cookie("session", token, secure=False, httponly=False, samesite="none")
    return {"warning": WARNING_BANNER, "token": token, "encoded_password": base64.b64encode(password.encode()).decode()}
