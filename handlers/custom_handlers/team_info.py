from typing import Dict

from loader import bot

from telebot.types import Message, CallbackQuery

from states.team_info_state import TeamInfoState

from API_requests.team_info_req import get_team_info
from API_requests.team_fixtures_req import get_team_fixtures
from API_requests.team_info_req import get_team_id
from API_requests.team_player_req import get_player_info
from API_requests.team_results_req import get_team_results

from keyboards.inline.choose_team import team_list
from keyboards.inline.choose_info import info_type

from database.models import History, db

with db:
    db.create_tables([History])

    @bot.message_handler(commands=['team_search'])
    def team_info(message: Message) -> None:
        """
        After command /start, function sends message and changes state to search

        :param message:
        :type message: Message

        :return: None
        """
        bot.set_state(message.from_user.id, TeamInfoState.search, message.chat.id)
        bot.send_message(message.from_user.id, f'Hi, {message.from_user.full_name}! \n'
                                               f'Search ...')


    @bot.message_handler(state=TeamInfoState.search)
    def team_info(message: Message) -> None:
        """
            Function sends message with buttons and changes state to team

            :param message:
            :type message: Message

            :return: None
        """
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['team'] = message.text
        bot.set_state(message.from_user.id, TeamInfoState.team, message.chat.id)
        bot.send_message(message.from_user.id, 'Search results. Choose your team:',
                         reply_markup=team_list((data['team'])))


    @bot.callback_query_handler(state=TeamInfoState.team, func=lambda call: True)
    def team_callback(call: CallbackQuery) -> Dict:
        """
            Callback function. Sends message with buttons and changes state to info.

            :param call:
            :type call: CallbackQuery

            :return: data
            :rtype: Dict
        """
        with bot.retrieve_data(call.from_user.id, call.message.chat.id) as data:
            data['team'] = call.data
            History.create(search=' ', search_result=call.data)
        bot.answer_callback_query(call.id)
        bot.set_state(call.from_user.id, TeamInfoState.info, call.message.chat.id)
        bot.send_message(call.from_user.id, get_team_info(call.data), reply_markup=info_type())

        return data


    @bot.callback_query_handler(state=TeamInfoState.info, func=lambda call: True)
    def team_info_callback(call: CallbackQuery) -> None:
        """
            Callback function. Sends message with buttons and changes state to info or search.

            :param call:
            :type call: CallbackQuery

            :return:
        """
        bot.answer_callback_query(call.id)
        bot.set_state(call.from_user.id, TeamInfoState.info, call.message.chat.id)
        if call.data == 'newt_btn':
            bot.set_state(call.from_user.id, TeamInfoState.search, call.message.chat.id)
            bot.send_message(call.from_user.id, '/team_search')
        elif call.data == 'fxt_btn':
            with bot.retrieve_data(call.from_user.id, call.message.chat.id) as data:
                bot.send_message(call.from_user.id, get_team_fixtures(get_team_id(data['team'])),
                                 reply_markup=info_type())
        elif call.data == 'sqd_btn':
            with bot.retrieve_data(call.from_user.id, call.message.chat.id) as data:
                bot.send_message(call.from_user.id, get_player_info(get_team_id(data['team'])),
                                 reply_markup=info_type())
        elif call.data == 'res_btn':
            with bot.retrieve_data(call.from_user.id, call.message.chat.id) as data:
                bot.send_message(call.from_user.id, get_team_results(get_team_id(data['team'])),
                                 reply_markup=info_type())
