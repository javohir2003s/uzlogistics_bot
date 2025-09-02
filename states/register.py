# states/register_router.py
from aiogram.fsm.state import State, StatesGroup

class RegisterState(StatesGroup):
    language = State()
    full_name = State()
    phone_number = State()
