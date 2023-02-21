from loader import bot

from telebot.types import Message

from database import models
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
@bot.message_handler(commands=['history'])
def bot_history(message: Message):
    """
        Help command

        :param message:
        :type message: Message
        :return:
    """
    count = 0
    for el in models.History.select()[::-1]:
        count += 1
        if count == 10:
            break
        data = f'Search result: {el.search_result}'
        bot.send_message(message.from_user.id, data)
