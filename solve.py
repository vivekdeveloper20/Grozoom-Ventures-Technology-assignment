import requests
import base64
import hashlib
import time
import json

# ----------------------------------------------------------
# EDUCATIONAL PURPOSE ONLY (LOCALHOST DEMO)
# ----------------------------------------------------------

USERNAME = "intern"
PASSWORD = "1234"
APP_SECRET = "X9_Pc3_Salt_v2"       
LOCAL_URL = "http://51.195.24.179:5005//api/login"  


def generate_token(u, p):
    """username::password -> base64"""
    raw = f"{u}::{p}"
    return base64.b64encode(raw.encode()).decode()


def generate_signature(token, ts):
    """MD5(token + ts + secret)"""
    raw = (token + ts + APP_SECRET).encode()
    return hashlib.md5(raw).hexdigest()


def submit_request():
    # 1. Generate token
    token = generate_token(USERNAME, PASSWORD)

    # 2. Unix timestamp
    timestamp = str(int(time.time()))

    # 3. Signature
    signature = generate_signature(token, timestamp)

    # 4. Request payload
    payload = {
        "auth_token": token,
        "timestamp": timestamp,
        "signature": signature
    }

    # 5. Headers
    headers = {
        "Content-Type": "application/json",
        "X-Client-Version": "2.1.0"
    }

    print("Sending request to local server...")
    print("Payload:")
    print(json.dumps(payload, indent=4))

    try:
        # SAFE LOCAL REQUEST
        resp = requests.post(LOCAL_URL, headers=headers, json=payload)

        print("\n--- Response ---")
        print("Status:", resp.status_code)
        print("Body:", resp.text)

    except Exception as e:
        print("Error:", e)


# Run function
if __name__ == "__main__":
    print("Script is running...\n")
    submit_request()
    print("\nReached end of script.")
