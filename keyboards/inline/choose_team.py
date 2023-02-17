from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from API_requests.team_search_req import get_team_list


def team_list(name) -> InlineKeyboardMarkup:
    """
        Function creates inline buttons

        :return: teams_btn
        :rtype: InlineKeyboardMarkup
    """
    teams = get_team_list(name)
    teams_btn = InlineKeyboardMarkup()

    for team in teams:
        teams_btn.add(InlineKeyboardButton(text=team['team_name'], callback_data=team['team_name']))

    return teams_btn
