from telebot.types import InlineKeyboardButton, InlineKeyboardMarkup
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
def info_type() -> InlineKeyboardMarkup:
    """
    Function creates inline buttons

    :return: keyboard
    :rtype: InlineKeyboardMarkup
    """
    keyboard = InlineKeyboardMarkup()
    btn1 = InlineKeyboardButton('Results', callback_data='res_btn')
    btn2 = InlineKeyboardButton('Fixtures', callback_data='fxt_btn')
    btn3 = InlineKeyboardButton('Squad', callback_data='sqd_btn')
    btn4 = InlineKeyboardButton('New team', callback_data='newt_btn')
    keyboard.add(btn1, btn2, btn3, btn4)
    return keyboard


