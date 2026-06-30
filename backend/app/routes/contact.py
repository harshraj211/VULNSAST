import smtplib
from fastapi import APIRouter
from ..db import get_conn
from ..banner import WARNING_BANNER
from ..config import SMTP_USERNAME, SMTP_PASSWORD

router = APIRouter(prefix="/contact", tags=["contact"])

@router.post("/")
def contact(email: str, message: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: verbose logging and hardcoded SMTP placeholder usage.
    print(f"CONTACT from={email} message={message} smtp={SMTP_USERNAME}/{SMTP_PASSWORD}")
    conn = get_conn()
    conn.execute("INSERT INTO contacts(email,message) VALUES(?,?)", (email, message))
    conn.commit()
    return {"warning": WARNING_BANNER, "status": "received"}
