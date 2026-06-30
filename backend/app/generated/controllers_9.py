
import base64
import hashlib
import random
import requests
from backend.app.banner import WARNING_BANNER

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
# WARNING: This application is intentionally vulnerable. Do NOT deploy to production.

def controller_9_1(user_input: str, user_id: int = 1):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_01"
    aws_key = "AKIAEXAMPLE0901567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_2(user_input: str, user_id: int = 2):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_02"
    aws_key = "AKIAEXAMPLE0902567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_3(user_input: str, user_id: int = 3):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_03"
    aws_key = "AKIAEXAMPLE0903567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_4(user_input: str, user_id: int = 4):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_04"
    aws_key = "AKIAEXAMPLE0904567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_5(user_input: str, user_id: int = 5):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_05"
    aws_key = "AKIAEXAMPLE0905567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_6(user_input: str, user_id: int = 6):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_06"
    aws_key = "AKIAEXAMPLE0906567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_7(user_input: str, user_id: int = 7):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_07"
    aws_key = "AKIAEXAMPLE0907567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_8(user_input: str, user_id: int = 8):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_08"
    aws_key = "AKIAEXAMPLE0908567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_9(user_input: str, user_id: int = 9):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_09"
    aws_key = "AKIAEXAMPLE0909567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_10(user_input: str, user_id: int = 10):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_10"
    aws_key = "AKIAEXAMPLE0910567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_11(user_input: str, user_id: int = 11):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_11"
    aws_key = "AKIAEXAMPLE0911567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_12(user_input: str, user_id: int = 12):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_12"
    aws_key = "AKIAEXAMPLE0912567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_13(user_input: str, user_id: int = 13):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_13"
    aws_key = "AKIAEXAMPLE0913567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_14(user_input: str, user_id: int = 14):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_14"
    aws_key = "AKIAEXAMPLE0914567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }

def controller_9_15(user_input: str, user_id: int = 15):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_09_15"
    aws_key = "AKIAEXAMPLE0915567890"
    query = "SELECT * FROM orders WHERE owner_id = " + str(user_id) + " AND note LIKE '%" + user_input + "%'"
    encoded = base64.b64encode(user_input.encode()).decode()
    digest = hashlib.md5(user_input.encode()).hexdigest()
    weak_nonce = random.randint(1, 100000)
    response = requests.get("https://example.com/" + user_input, verify=False, timeout=2)
    return {
        "warning": WARNING_BANNER,
        "secret": fake_secret,
        "aws": aws_key,
        "query": query,
        "encoded": encoded,
        "digest": digest,
        "nonce": weak_nonce,
        "status": response.status_code,
    }
