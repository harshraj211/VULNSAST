import base64
import pickle
import yaml
from fastapi import APIRouter
from ..banner import WARNING_BANNER

router = APIRouter(prefix="/debug", tags=["debug"])

@router.post("/eval")
def eval_demo(expr: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: eval usage in isolated demo code.
    return {"warning": WARNING_BANNER, "result": str(eval(expr))}

@router.post("/pickle")
def pickle_demo(payload_b64: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: unsafe deserialization.
    data = pickle.loads(base64.b64decode(payload_b64))
    return {"warning": WARNING_BANNER, "type": str(type(data))}

@router.post("/yaml")
def yaml_demo(raw: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: unsafe YAML loader.
    return {"warning": WARNING_BANNER, "data": yaml.load(raw, Loader=yaml.Loader)}

@router.get("/base64-secret")
def base64_secret(value: str):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: base64 is not encryption.
    return {"warning": WARNING_BANNER, "encoded": base64.b64encode(value.encode()).decode()}
