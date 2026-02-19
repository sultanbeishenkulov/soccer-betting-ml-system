import requests
import json

uri = 'https://api.football-data.org/v4/matches'
headers = { 'X-Auth-Token': '381bda6663274d439b8b67035c25f6d4' }

response = requests.get(uri, headers=headers)
for match in response.json()['matches']:
  print(match)