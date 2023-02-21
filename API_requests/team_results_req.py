import requests
from datetime import datetime, timezone, date, timedelta
from config_data import config
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
def get_team_results(team_id: int) -> str:
    """
        Function returns information about squad by team name

        :param team_id: team ID
        :type team_id: int

        :return: results
        :rtype: str
    """

    url = "https://api-football-v1.p.rapidapi.com/v3/fixtures"

    querystring = {"season": "2022", "team": team_id, "from": date.today() - timedelta(days=120), "to": date.today()}

    headers = {
        "X-RapidAPI-Key": config.RAPID_API_KEY,
        "X-RapidAPI-Host": config.HOST_API
    }

    response = requests.request("GET", url, headers=headers, params=querystring)
    response = response.json()

    results = ''

    for i_fixture in response['response'][::-1]:
        league = i_fixture['league']['name']
        league_round = i_fixture['league']['round']
        date_i = i_fixture['fixture']['date']
        date_i = datetime.fromisoformat(date_i).astimezone(timezone.utc)
        date_i.strftime('%Y-%m-%d %H:%M:%S')
        stadium = i_fixture['fixture']['venue']['name']
        home_team = i_fixture['teams']['home']['name']
        away_team = i_fixture['teams']['away']['name']
        goal_home = i_fixture['goals']['home']
        goal_away = i_fixture['goals']['away']
        results += f'League: {league}\nLeague round: {league_round}\nStadium: {stadium}\n' \
                   f'{home_team} {goal_home} : {goal_away} {away_team}\n{date_i}\n\n'

    return results
