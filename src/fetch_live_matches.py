import os
import requests 
import pandas as pd
from dotenv import load_dotenv

#Load API keys
load_dotenv()
API_KEY = os.getenv("SOCCER_API_KEY")
BASE_URL = "https://api.football-data.org/v4/matches"

HEADERS = {"X-Auth-Token": API_KEY}

def fetch_live_matches(competition=None):
    url = BASE_URL
    if competition: 
        url += f"?competitions={competition}"

    response = requests.get(url, headers = HEADERS)
    if response.status_code != 200:
        print(f"Error: {response.status_code} - {response.text}")
        return None

    data = response.json()
    matches = pd.json_normalize(data['matches'])
    return matches


if __name__ == "__main__":
    df = fetch_live_matches("PL")
    if df is not None:
        df.to_csv("data/live_matches.csv", index = False)
        print("Live matches saved to (live_matches.csv)")
