from dotenv import load_dotenv
import os, requests, pandas as pd, time

load_dotenv()
ACCESS_TOKEN = os.getenv("STRAVA_ACCESS_TOKEN")
headers = {'Authorization': f'Bearer {ACCESS_TOKEN}'}
base_url = "https://www.strava.com/api/v3"
save_dir = "strava_data"
os.makedirs(save_dir, exist_ok=True)

auth_check = requests.get(f"{base_url}/athlete", headers=headers)
if auth_check.status_code == 401:
    raise SystemExit("Access token invalid or expired. Generate a new one with 'activity:read_all' scope.")
if auth_check.status_code != 200:
    raise SystemExit(f"API error during authorization check: {auth_check.status_code}")

all_activities = []
page = 1
print("Fetching all accessible Strava activities...")

while True:
    r = requests.get(
        f"{base_url}/athlete/activities",
        headers=headers,
        params={"per_page": 200, "page": page}
    )
    if r.status_code == 401:
        raise SystemExit("Authorization failed. Ensure your token has 'activity:read_all' scope.")
    if r.status_code != 200:
        raise SystemExit(f"Error fetching activities: {r.status_code} {r.text}")
    activities = r.json()
    if not activities:
        break
    all_activities.extend(activities)
    page += 1
    time.sleep(0.2)

print(f"Total activities fetched: {len(all_activities)}")

if not all_activities:
    raise SystemExit("No activities returned. Confirm 'activity:read_all' scope or check if your account has activities.")

df_activities = pd.DataFrame(all_activities)
summary_path = f"{save_dir}/strava_activities_all_time.csv"
df_activities.to_csv(summary_path, index=False)
print(f"Summary saved to {summary_path}")