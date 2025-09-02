from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from keyboards.main_menu import main_menu_kb
from states.register import RegisterState
from keyboards.language import language_kb
from keyboards.contact import contact_kb
from config import BASE_API_URL
import httpx
from aiogram.filters import Command


router = Router()


@router.message(Command("start"))
async def start(message: Message, state: FSMContext):
    tg_id = message.from_user.id

    async with httpx.AsyncClient(base_url=BASE_API_URL) as client:
        response = await client.get(f"{BASE_API_URL}/accounts/user/{tg_id}")

    if response.status_code == 200 and response.json().get("user"):
        await message.answer("✅ Siz allaqachon ro'yxatdan o'tgansiz.")
        await message.answer("Asosiy menyu:", reply_markup=main_menu_kb())

        await state.clear()
        return

    await state.set_state(RegisterState.language)
    await message.answer("Tilni tanlang / Choose language / Выберите язык:", reply_markup=language_kb)


@router.message(RegisterState.language)
async def choose_language(message: Message, state: FSMContext):
    lang_map = {
        "🇷🇺 Русский": "ru",
        "🇺🇿 O‘zbekcha": "uz",
        "🇬🇧 English": "en"
    }
    lang = lang_map.get(message.text, "ru")

    if not lang:
        await message.answer("Iltimos, tugmadan foydalaning.")
        return


    await state.update_data(language=lang)
    await state.set_state(RegisterState.full_name)
    await message.answer("Ismingizni kiriting:")


@router.message(RegisterState.full_name)
async def get_full_name(message: Message, state: FSMContext):
    await state.update_data(full_name=message.text)
    await state.set_state(RegisterState.phone_number)
    await message.answer("Telefon raqamingizni yuboring:", reply_markup=contact_kb)


@router.message(RegisterState.phone_number, F.contact)
async def get_phone_number(message: Message, state: FSMContext):
    phone = message.contact.phone_number
    data = await state.get_data()

    payload = {
        "tg_id": message.from_user.id,
        "full_name": data["full_name"],
        "phone_number": phone,
        "language": data["language"]
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(f"{BASE_API_URL}/accounts/register", json=payload)

    if response.status_code == 201:
        await message.answer("✅ Ro'yxatdan muvaffaqiyatli o'tdingiz!", reply_markup=None)
        await message.answer("Asosiy menyu:", reply_markup=main_menu_kb())


    elif response.status_code == 400:
        await message.answer("⚠️ Bu telefon raqam orqali ro'yxatdan o'tilgan.")
    else:
        await message.answer("❌ Xatolik yuz berdi, keyinroq urinib ko'ring.")

    await state.clear()






















