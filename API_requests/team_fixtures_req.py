import requests
from datetime import datetime, timezone
from config_data import config
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
def get_team_fixtures(team_id: int) -> str:
    """
    Function returns fixtures by team id

    :param team_id: Team id
    :type team_id: int

    :return: fixtures
    :rtype: str
    """

    url = "https://api-football-v1.p.rapidapi.com/v3/fixtures"

    querystring = {"team": team_id, "next": "50"}

    headers = {
        "X-RapidAPI-Key": config.RAPID_API_KEY,
        "X-RapidAPI-Host": config.HOST_API
    }

    response = requests.request("GET", url, headers=headers, params=querystring)
    response = response.json()

    fixtures = ''

    for i_fixture in response['response']:
        league = i_fixture['league']['name']
        league_round = i_fixture['league']['round']
        date = i_fixture['fixture']['date']
        date = datetime.fromisoformat(date).astimezone(timezone.utc)
        date.strftime('%Y-%m-%d %H:%M:%S')
        stadium = i_fixture['fixture']['venue']['name']
        home_team = i_fixture['teams']['home']['name']
        away_team = i_fixture['teams']['away']['name']

        fixtures += league + '\n' + league_round + '\n' + stadium + '\n' + home_team + ' : ' + away_team + ' ' + \
                    str(date) + '\n' * 2

    return fixtures
