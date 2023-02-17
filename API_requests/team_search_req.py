from urllib.request import urlopen

import requests

from config_data import config


def get_team_list(name):
    url = "https://api-football-v1.p.rapidapi.com/v3/teams"

    querystring = {"search": name}

    headers = {
        "X-RapidAPI-Key": config.RAPID_API_KEY,
        "X-RapidAPI-Host": config.HOST_API
    }

    response = requests.request("GET", url, headers=headers, params=querystring)
    response = response.json()

    if response:
        teams = list()
        team = ''
        for i_team in response['response']:
            for key, value in i_team['team'].items():
                if key == 'name':
                    team = value
            teams.append({'team_name': team})

        return teams
