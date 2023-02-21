from telebot.handler_backends import State, StatesGroup
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
class TeamInfoState(StatesGroup):
    """
    Class TeamInfoState. Set States
    """
    search = State()
    team = State()
    info = State()
