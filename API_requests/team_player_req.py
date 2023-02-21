import requests

from config_data import config
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
def get_player_info(team_id: int) -> str:
    """
        Function returns information about squad by team name

        :param team_id: team name
        :type team_id: int

        :return: player_info
        :rtype: str
    """

    url = "https://api-football-v1.p.rapidapi.com/v3/players/squads"

    querystring = {"team": team_id}

    headers = {
        "X-RapidAPI-Key": config.RAPID_API_KEY,
        "X-RapidAPI-Host": config.HOST_API
    }

    response = requests.request("GET", url, headers=headers, params=querystring)
    response = response.json()

    player_info = ''

    if response:
        for i_fixture in response['response']:
            for j_fixture in i_fixture['players']:
                name = j_fixture['name']
                age = j_fixture['age']
                number = j_fixture['number']
                position = j_fixture['position']

                player_info += f'Name: {name}\nNumber: {number}\nAge: {age}\nPosition: {position}\n\n'

    return player_info
