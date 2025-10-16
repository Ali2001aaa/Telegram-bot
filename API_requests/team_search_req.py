from typing import List

import requests

from config_data import config
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
def get_team_list(name: str) -> List:
    """
        Function returns search results

        :param name: team ID
        :type name: int

        :return: teams
        :rtype: List
    """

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
