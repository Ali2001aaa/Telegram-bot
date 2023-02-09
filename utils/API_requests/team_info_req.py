import requests
from config_data import config


def get_team_info(name):
    url = "https://api-football-v1.p.rapidapi.com/v3/teams"

    querystring = {"name": name}

    headers = {
        "X-RapidAPI-Key": config.RAPID_API_KEY,
        "X-RapidAPI-Host": config.HOST_API
    }

    response = requests.request("GET", url, headers=headers, params=querystring, timeout=5)
    response = response.json()
    print(response)

    for key in response['response']:
        for keys, value in key['team'].items():
            print(keys, value)
