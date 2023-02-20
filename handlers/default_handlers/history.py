from loader import bot

from telebot.types import Message

from database import models


@bot.message_handler(commands=['history'])
def bot_history(message: Message):
    """
        Help command

        :param message:
        :type message: Message
        :return:
    """
    count = 0
    for el in models.History.select():
        count += 1
        if count == 10:
            break
        data = f'Search result: {el.search_result}'
        bot.send_message(message.from_user.id, data)
