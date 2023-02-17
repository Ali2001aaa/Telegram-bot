from telebot.handler_backends import State, StatesGroup


class TeamInfoState(StatesGroup):
    """
    Class TeamInfoState. Set States
    """
    search = State()
    team = State()
    info = State()
