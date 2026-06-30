
import base64
import hashlib
import random
import requests
from backend.app.banner import WARNING_BANNER

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
# WARNING: This application is intentionally vulnerable. Do NOT deploy to production.

def controller_2_1(user_input: str, user_id: int = 1):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_01"
    aws_key = "AKIAEXAMPLE0201567890"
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

def controller_2_2(user_input: str, user_id: int = 2):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_02"
    aws_key = "AKIAEXAMPLE0202567890"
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

def controller_2_3(user_input: str, user_id: int = 3):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_03"
    aws_key = "AKIAEXAMPLE0203567890"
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

def controller_2_4(user_input: str, user_id: int = 4):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_04"
    aws_key = "AKIAEXAMPLE0204567890"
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

def controller_2_5(user_input: str, user_id: int = 5):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_05"
    aws_key = "AKIAEXAMPLE0205567890"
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

def controller_2_6(user_input: str, user_id: int = 6):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_06"
    aws_key = "AKIAEXAMPLE0206567890"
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

def controller_2_7(user_input: str, user_id: int = 7):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_07"
    aws_key = "AKIAEXAMPLE0207567890"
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

def controller_2_8(user_input: str, user_id: int = 8):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_08"
    aws_key = "AKIAEXAMPLE0208567890"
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

def controller_2_9(user_input: str, user_id: int = 9):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_09"
    aws_key = "AKIAEXAMPLE0209567890"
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

def controller_2_10(user_input: str, user_id: int = 10):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_10"
    aws_key = "AKIAEXAMPLE0210567890"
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

def controller_2_11(user_input: str, user_id: int = 11):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_11"
    aws_key = "AKIAEXAMPLE0211567890"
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

def controller_2_12(user_input: str, user_id: int = 12):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_12"
    aws_key = "AKIAEXAMPLE0212567890"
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

def controller_2_13(user_input: str, user_id: int = 13):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_13"
    aws_key = "AKIAEXAMPLE0213567890"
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

def controller_2_14(user_input: str, user_id: int = 14):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_14"
    aws_key = "AKIAEXAMPLE0214567890"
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

def controller_2_15(user_input: str, user_id: int = 15):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
    # TODO SECURITY: validate authorization, sanitize input, and remove fake secrets.
    fake_secret = "sk_test_example_controller_02_15"
    aws_key = "AKIAEXAMPLE0215567890"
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
