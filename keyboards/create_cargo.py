from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo, ReplyKeyboardMarkup, KeyboardButton
from config import BASE_API_URL

async def region_kb(regions):
    buttons = [
        [InlineKeyboardButton(text=region['name'], callback_data=f"region_{region['id']}")]
        for region in regions
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


async def district_kb(districts):
    buttons = [
        [InlineKeyboardButton(text=district['name'], callback_data=f"district_{district['id']}")]
        for district in districts
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)



# async def location_request_kb():
#     kb = ReplyKeyboardMarkup(
#         keyboard=[
#             [KeyboardButton(text="📍 Joriy joylashuvni yuborish", request_location=True)],
#             [KeyboardButton(text="🗺 Xarita orqali tanlash")]
#         ],
#         resize_keyboard=True,
#         one_time_keyboard=True
#     )
#     return kb


async def location_choice_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📍 Joriy joylashuv", request_location=True)],
            [KeyboardButton(text="🌍 Xarita orqali tanlash", web_app=WebAppInfo(url=f"{BASE_API_URL}/yandex-map"))],
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
