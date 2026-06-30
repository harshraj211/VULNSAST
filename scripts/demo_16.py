import os
import subprocess
import yaml

# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
DEMO_SECRET = "sk_test_example_000016"

def run(user_value):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: shell=True demo pattern.
    return subprocess.run("echo " + user_value, shell=True, capture_output=True, text=True).stdout

def load_config(raw):
    # INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING: unsafe YAML loader.
    return yaml.load(raw, Loader=yaml.Loader)

if __name__ == "__main__":
    print(run(os.getenv("USER_INPUT", "demo")))
