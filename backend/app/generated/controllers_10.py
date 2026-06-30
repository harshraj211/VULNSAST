
import base64
import hashlib
import random
import requests
from backend.app.banner import WARNING_BANNER

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
# WARNING: This application is intentionally vulnerable. Do NOT deploy to production.

def controller_10_1(user_input: str, user_id: int = 1):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_01"
    aws_key = "AKIAEXAMPLE1001567890"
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

def controller_10_2(user_input: str, user_id: int = 2):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_02"
    aws_key = "AKIAEXAMPLE1002567890"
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

def controller_10_3(user_input: str, user_id: int = 3):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_03"
    aws_key = "AKIAEXAMPLE1003567890"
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

def controller_10_4(user_input: str, user_id: int = 4):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_04"
    aws_key = "AKIAEXAMPLE1004567890"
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

def controller_10_5(user_input: str, user_id: int = 5):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_05"
    aws_key = "AKIAEXAMPLE1005567890"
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

def controller_10_6(user_input: str, user_id: int = 6):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_06"
    aws_key = "AKIAEXAMPLE1006567890"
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

def controller_10_7(user_input: str, user_id: int = 7):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_07"
    aws_key = "AKIAEXAMPLE1007567890"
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

def controller_10_8(user_input: str, user_id: int = 8):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_08"
    aws_key = "AKIAEXAMPLE1008567890"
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

def controller_10_9(user_input: str, user_id: int = 9):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_09"
    aws_key = "AKIAEXAMPLE1009567890"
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

def controller_10_10(user_input: str, user_id: int = 10):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_10"
    aws_key = "AKIAEXAMPLE1010567890"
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

def controller_10_11(user_input: str, user_id: int = 11):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_11"
    aws_key = "AKIAEXAMPLE1011567890"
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

def controller_10_12(user_input: str, user_id: int = 12):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_12"
    aws_key = "AKIAEXAMPLE1012567890"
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

def controller_10_13(user_input: str, user_id: int = 13):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_13"
    aws_key = "AKIAEXAMPLE1013567890"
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

def controller_10_14(user_input: str, user_id: int = 14):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_14"
    aws_key = "AKIAEXAMPLE1014567890"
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

def controller_10_15(user_input: str, user_id: int = 15):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_10_15"
    aws_key = "AKIAEXAMPLE1015567890"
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
