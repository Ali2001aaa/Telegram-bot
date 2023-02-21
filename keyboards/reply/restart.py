from telebot.types import KeyboardButton, ReplyKeyboardMarkup
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
def restart() -> ReplyKeyboardMarkup:
    """
    Function creates reply button

    :return: keyboard
    :rtype: ReplyKeyboardMarkup
    """
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('/team_search')
    keyboard.add(btn1)
    return keyboard


