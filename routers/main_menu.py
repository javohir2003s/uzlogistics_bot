import httpx
from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove, CallbackQuery
from aiogram.fsm.context import FSMContext
from states.cargo import CargoState
from keyboards.create_cargo import region_kb
from keyboards.main_menu import cargo_truck_create_menu
from keyboards.main_menu import main_menu_kb
from config import BASE_API_URL

router = Router()


@router.message(F.text == "➕ E’lon berish")
async def show_ads_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Yangi e'lon yaratish", reply_markup=cargo_truck_create_menu())


@router.message(F.text == "🔙 Orqaga")
async def back_to_main_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Asosiy menyu:", reply_markup=main_menu_kb())


@router.message(F.text == "❌ Bekor qilish")
async def cancel_process(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("❌ Jarayon bekor qilindi", reply_markup=main_menu_kb())
