import json
import httpx
from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove, CallbackQuery
from aiogram.fsm.context import FSMContext
from states.cargo import CargoState
from keyboards.create_cargo import region_kb, district_kb, location_choice_kb
from keyboards.main_menu import main_menu_kb, main_adv
from config import BASE_API_URL


router = Router()


@router.message(F.text == "🔎 Faol e'lonlar")
async def active_ads(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Faol e'lonlar", reply_markup=main_adv())