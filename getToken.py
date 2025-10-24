import os
import requests
from dotenv import load_dotenv

load_dotenv()

client_id = os.getenv("STRAVA_CLIENT_ID")
client_secret = os.getenv("STRAVA_CLIENT_SECRET")
refresh_token = os.getenv("STRAVA_REFRESH_TOKEN")

# Use refresh token if available, otherwise use authorization code
authorization_code = os.getenv("STRAVA_AUTH_CODE")

if refresh_token:
    payload = {
        "client_id": client_id,
        "client_secret": client_secret,
        "grant_type": "refresh_token",
        "refresh_token": refresh_token
    }
else:
    payload = {
        "client_id": client_id,
        "client_secret": client_secret,
        "code": authorization_code,
        "grant_type": "authorization_code"
    }

r = requests.post("https://www.strava.com/oauth/token", data=payload)

if r.status_code != 200:
    print(f"Error: {r.status_code}")
    print(r.text)
else:
    tokens = r.json()
    print(tokens)