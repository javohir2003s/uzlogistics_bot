from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from aiogram.utils.web_app import WebAppChat

from config import BASE_API_URL


def main_menu_kb():
    buttons = [
        [KeyboardButton(text="➕ E’lon berish"), KeyboardButton(text="🔎 Faol e'lonlar")],
        [KeyboardButton(text="⚙️ Sozlamalar")],
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)


def cargo_truck_create_menu():
    buttons = [
        [KeyboardButton(text="📦 Yangi yuk yaratish"), KeyboardButton(text="🚚 Fura yaratish")],
        [KeyboardButton(text="🔙 Orqaga")],
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)


def main_adv():
    buttons = [
        [
            KeyboardButton(
                text="📦 Faol yuklar",
                web_app=WebAppInfo(url=f"{BASE_API_URL}/cargos/active")
            ),
            KeyboardButton(text="🚚 Faol furachilar")
        ],
        [KeyboardButton(text="🔙 Orqaga")],
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)


def cancel_button():
    buttons = [
        [KeyboardButton(text="❌ Bekor qilish")],

    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
