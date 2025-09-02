from os import environ
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = environ.get('BOT_TOKEN')
BASE_API_URL = environ.get('BASE_API_URL')