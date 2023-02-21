from telebot.types import BotCommand
from config_data.config import DEFAULT_COMMANDS
from loguru import logger

logger.add('debug.json', format="{time} {level} {message}", level="DEBUG", rotation="10:00", compression="zip",
           serialize=True)


@logger.catch
def set_default_commands(bot):
    """
    Function. Set commands
    :param bot:
    :return:
    """
    bot.set_my_commands(
        [BotCommand(*i) for i in DEFAULT_COMMANDS]
    )
