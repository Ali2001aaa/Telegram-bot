from telebot.types import Message

from loader import bot
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
@bot.message_handler(commands=['start'])
def bot_start(message: Message):
    """
        Start command

        :param message:
        :type message: Message
        :return:
    """
    bot.send_message(message.from_user.id, f"Hi, {message.from_user.full_name}!. Press /team_search to start!")
