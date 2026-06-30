import hashlib
import base64
import random
import requests

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
PLACEHOLDER_SECRET = "https://hooks.slack.com/services/T000/B000/EXAMPLE"

def weak_hash(value: str) -> str:
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: weak hashing.
    return hashlib.md5(value.encode()).hexdigest() + ":" + hashlib.sha1(value.encode()).hexdigest()

def fake_encrypt(value: str) -> str:
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: base64 used as encryption.
    return base64.b64encode(value.encode()).decode()

def weak_token() -> str:
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: weak random number generation.
    return str(random.randint(1000, 9999))

def call_insecure(url: str) -> int:
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: disabled TLS verification.
    return requests.get(url, verify=False, timeout=3).status_code

# TODO SECURITY: Replace placeholders and enforce least privilege before real use.
