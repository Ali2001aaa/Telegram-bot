import os
from dotenv import load_dotenv, find_dotenv

if not find_dotenv():
    exit('File .env not existing.')
else:
    load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
RAPID_API_KEY = os.getenv('RAPID_API_KEY')
HOST_API = os.getenv('HOST_API')
DEFAULT_COMMANDS = (
    ('start', "Запустить бота"),
    ('help', "Вывести справку"),
    ('survey', "Данные"),
    ('team_info', 'Статистика команд')
)
