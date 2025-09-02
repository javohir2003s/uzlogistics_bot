# keyboards/role.py

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def choose_role_kb():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🚛 Furachi", callback_data="role_driver"),
            InlineKeyboardButton(text="📦 Yuk jo‘natuvchi", callback_data="role_client")
        ]
    ])
    return kb

