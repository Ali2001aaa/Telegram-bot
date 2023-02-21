import requests

from config_data import config
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
def get_team_info(name: str) -> str:
    """
        Function returns information about team by team name

        :param name: team name
        :type: str

        :return: info
        :rtype: str
    """

    url = "https://api-football-v1.p.rapidapi.com/v3/teams"

    querystring = {"name": name}

    headers = {
        "X-RapidAPI-Key": config.RAPID_API_KEY,
        "X-RapidAPI-Host": config.HOST_API
    }

    response = requests.request("GET", url, headers=headers, params=querystring)
    response = response.json()

    if response:
        info = ''
        for i_response in response['response']:
            for r_key, r_value in i_response.items():
                if r_key == 'team':
                    for t_key, t_value in r_value.items():
                        if t_key == 'id' or t_key == 'code' or t_key == 'national':
                            continue
                        else:
                            info += str(t_key) + ' ' + str(t_value) + '\n'

        return info


@logger.catch
def get_team_id(name: str) -> int:
    """
        Function returns team id by team name

        :param name: team name
        :type: str

        :return: team_id
        :rtype: int
    """

    url = "https://api-football-v1.p.rapidapi.com/v3/teams"

    querystring = {"name": name}

    headers = {
        "X-RapidAPI-Key": config.RAPID_API_KEY,
        "X-RapidAPI-Host": config.HOST_API
    }

    response = requests.request("GET", url, headers=headers, params=querystring)
    response = response.json()

    for i_response in response['response']:
        team_id = i_response['team']['id']
        return team_id
