from telebot.handler_backends import State, StatesGroup


class TeamInfoState(StatesGroup):
    team = State()
