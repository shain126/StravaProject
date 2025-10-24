from dotenv import load_dotenv
import requests, pandas as pd

load_dotenv()

ACCESS_TOKEN = os.getenv("STRAVA_ACCESS_TOKEN")

headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}

# Get your recent 30 activities
r = requests.get("https://www.strava.com/api/v3/athlete/activities", headers=headers)
activities = r.json()

df = pd.DataFrame(activities)
print(df[["name", "distance", "moving_time", "average_speed", "id"]].head())