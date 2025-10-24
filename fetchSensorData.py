from dotenv import load_dotenv
import os, requests, pandas as pd, time

load_dotenv()

ACCESS_TOKEN = os.getenv("STRAVA_ACCESS_TOKEN")

activity_id = 1234567890  # replace with your actual activity ID
headers = {'Authorization': f'Bearer {ACCESS_TOKEN}'}

r = requests.get(
    f"https://www.strava.com/api/v3/activities/{activity_id}/streams",
    params={"keys": "time,latlng,altitude,heartrate,cadence,watts", "key_by_type": "true"},
    headers=headers
)

streams = r.json()
data = {}
for key, content in streams.items():
    if "data" in content and isinstance(content['data'], list):
        data[key] = content['data']

for k, v in data.items():
    print(f"  {k}: {len(v)}")

min_length = min(len(v) for v in data.values())
for k in data.keys():
    data[k] = data[k][:min_length]

df_streams = pd.DataFrame({k: pd.Series(v) for k, v in data.items()})

print(df_streams.head())