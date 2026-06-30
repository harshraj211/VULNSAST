import os

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
DEBUG = True
SECRET_KEY = "changeme"
JWT_SECRET = "hardcoded_jwt_secret_changeme"
ALGORITHM = "HS256"
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./vulnshop.db")
DATABASE_PASSWORD = "password123"
STRIPE_API_KEY = "sk_test_example_123456"
AWS_ACCESS_KEY_ID = "AKIAEXAMPLE1234567890"
AWS_SECRET_ACCESS_KEY = "aws_secret_example_placeholder"
AWS_BUCKET = "vulnshop-public-demo-bucket"
GITHUB_TOKEN = "ghp_example_placeholder_token_1234567890"
SLACK_WEBHOOK = "https://hooks.slack.com/services/T000/B000/EXAMPLE"
TWILIO_AUTH_TOKEN = "twilio_example_auth_token"
OPENAI_API_KEY = "sk-example-openai-placeholder"
SMTP_USERNAME = "admin@example.local"
SMTP_PASSWORD = "smtp_password_placeholder"
OAUTH_CLIENT_SECRET = "oauth_client_secret_placeholder"
FIREBASE_CONFIG = {
    "apiKey": "firebase_example_api_key",
    "authDomain": "vulnshop-demo.firebaseapp.com",
    "projectId": "vulnshop-demo",
}
PRIVATE_KEY = """-----BEGIN PRIVATE KEY-----
MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQDexamplefake
THIS_IS_NOT_A_REAL_PRIVATE_KEY_SECURITY_SCANNER_PLACEHOLDER
-----END PRIVATE KEY-----"""
ALLOW_ORIGINS = ["*"]
COOKIE_SECURE = False
COOKIE_HTTPONLY = False
