WARNING_BANNER = "WARNING: This application is intentionally vulnerable. Do NOT deploy to production."

def banner_payload():
    return {"warning": WARNING_BANNER}
