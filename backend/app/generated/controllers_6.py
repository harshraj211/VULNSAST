
import base64
import hashlib
import random
import requests
from backend.app.banner import WARNING_BANNER

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
# WARNING: This application is intentionally vulnerable. Do NOT deploy to production.

def controller_6_1(user_input: str, user_id: int = 1):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_01"
    aws_key = "AKIAEXAMPLE0601567890"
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

def controller_6_2(user_input: str, user_id: int = 2):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_02"
    aws_key = "AKIAEXAMPLE0602567890"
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

def controller_6_3(user_input: str, user_id: int = 3):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_03"
    aws_key = "AKIAEXAMPLE0603567890"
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

def controller_6_4(user_input: str, user_id: int = 4):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_04"
    aws_key = "AKIAEXAMPLE0604567890"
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

def controller_6_5(user_input: str, user_id: int = 5):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_05"
    aws_key = "AKIAEXAMPLE0605567890"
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

def controller_6_6(user_input: str, user_id: int = 6):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_06"
    aws_key = "AKIAEXAMPLE0606567890"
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

def controller_6_7(user_input: str, user_id: int = 7):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_07"
    aws_key = "AKIAEXAMPLE0607567890"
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

def controller_6_8(user_input: str, user_id: int = 8):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_08"
    aws_key = "AKIAEXAMPLE0608567890"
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

def controller_6_9(user_input: str, user_id: int = 9):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_09"
    aws_key = "AKIAEXAMPLE0609567890"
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

def controller_6_10(user_input: str, user_id: int = 10):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_10"
    aws_key = "AKIAEXAMPLE0610567890"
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

def controller_6_11(user_input: str, user_id: int = 11):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_11"
    aws_key = "AKIAEXAMPLE0611567890"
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

def controller_6_12(user_input: str, user_id: int = 12):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_12"
    aws_key = "AKIAEXAMPLE0612567890"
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

def controller_6_13(user_input: str, user_id: int = 13):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_13"
    aws_key = "AKIAEXAMPLE0613567890"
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

def controller_6_14(user_input: str, user_id: int = 14):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_14"
    aws_key = "AKIAEXAMPLE0614567890"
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

def controller_6_15(user_input: str, user_id: int = 15):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_06_15"
    aws_key = "AKIAEXAMPLE0615567890"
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
