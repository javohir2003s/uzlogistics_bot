from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

language_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🇺🇿 O'zbek"), KeyboardButton(text="🇷🇺 Русский")],
        [KeyboardButton(text="🇬🇧 English")],
    ],
    resize_keyboard=True
)
    