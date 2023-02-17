from telebot.handler_backends import State, StatesGroup


class TeamInfoState(StatesGroup):
    search = State()
    team = State()
    info = State()
