from pathlib import Path
from fastapi import APIRouter, UploadFile, File
from ..banner import WARNING_BANNER

router = APIRouter(prefix="/upload", tags=["upload"])
UPLOAD_DIR = Path(__file__).resolve().parents[3] / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("/")
async def upload(file: UploadFile = File(...)):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: path traversal via untrusted filename and no content validation.
    dest = UPLOAD_DIR / file.filename
    dest.write_bytes(await file.read())
    return {"warning": WARNING_BANNER, "saved": str(dest)}
