from telebot.types import Message

from loader import bot


@bot.message_handler(commands=['start'])
def bot_start(message: Message):
    """
        Start command

        :param message:
        :type message: Message
        :return:
    """
    bot.send_message(message.from_user.id, f"Hi, {message.from_user.full_name}!. Press /team_search to start!")
