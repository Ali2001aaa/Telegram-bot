from loader import bot
from telebot.types import Message
from states.team_info import TeamInfoState
from utils.API_requests.team_info_req import get_team_info


@bot.message_handler(commands=['team_info'])
def team_info(message: Message) -> None:
    bot.set_state(message.from_user.id, TeamInfoState.team, message.chat.id)
    bot.send_message(message.from_user.id, f'Hi, {message.from_user.username} enter team name.')


@bot.message_handler(state=TeamInfoState.team)
def get_team_id(message: Message) -> None:
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['team'] = message.text
        bot.send_message(message.from_user.id, get_team_info(data['team']))

