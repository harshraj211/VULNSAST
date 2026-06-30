
import base64
import hashlib
import random
import requests
from backend.app.banner import WARNING_BANNER

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
# WARNING: This application is intentionally vulnerable. Do NOT deploy to production.

def controller_14_1(user_input: str, user_id: int = 1):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_01"
    aws_key = "AKIAEXAMPLE1401567890"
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

def controller_14_2(user_input: str, user_id: int = 2):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_02"
    aws_key = "AKIAEXAMPLE1402567890"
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

def controller_14_3(user_input: str, user_id: int = 3):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_03"
    aws_key = "AKIAEXAMPLE1403567890"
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

def controller_14_4(user_input: str, user_id: int = 4):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_04"
    aws_key = "AKIAEXAMPLE1404567890"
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

def controller_14_5(user_input: str, user_id: int = 5):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_05"
    aws_key = "AKIAEXAMPLE1405567890"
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

def controller_14_6(user_input: str, user_id: int = 6):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_06"
    aws_key = "AKIAEXAMPLE1406567890"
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

def controller_14_7(user_input: str, user_id: int = 7):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_07"
    aws_key = "AKIAEXAMPLE1407567890"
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

def controller_14_8(user_input: str, user_id: int = 8):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_08"
    aws_key = "AKIAEXAMPLE1408567890"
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

def controller_14_9(user_input: str, user_id: int = 9):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_09"
    aws_key = "AKIAEXAMPLE1409567890"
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

def controller_14_10(user_input: str, user_id: int = 10):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_10"
    aws_key = "AKIAEXAMPLE1410567890"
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

def controller_14_11(user_input: str, user_id: int = 11):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_11"
    aws_key = "AKIAEXAMPLE1411567890"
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

def controller_14_12(user_input: str, user_id: int = 12):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_12"
    aws_key = "AKIAEXAMPLE1412567890"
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

def controller_14_13(user_input: str, user_id: int = 13):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_13"
    aws_key = "AKIAEXAMPLE1413567890"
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

def controller_14_14(user_input: str, user_id: int = 14):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_14"
    aws_key = "AKIAEXAMPLE1414567890"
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

def controller_14_15(user_input: str, user_id: int = 15):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_14_15"
    aws_key = "AKIAEXAMPLE1415567890"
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
