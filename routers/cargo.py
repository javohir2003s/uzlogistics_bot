import json
import httpx
from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove, CallbackQuery
from aiogram.fsm.context import FSMContext
from states.cargo import CargoState
from keyboards.create_cargo import region_kb, district_kb, location_choice_kb
from keyboards.main_menu import main_menu_kb, cancel_button
from config import BASE_API_URL

router = Router()


@router.message(F.text == "📦 Yangi yuk yaratish")
async def start_cargo_creation(message: Message, state: FSMContext):
    await message.answer("Yuk yaratish bo‘limi", reply_markup=cancel_button())
    await state.clear()
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{BASE_API_URL}/cargos/regions/")
        regions = resp.json()
    await message.answer("Qaysi viloyatdan yuk jo'natiladi?", reply_markup=await region_kb(regions))
    await state.set_state(CargoState.from_region)


@router.callback_query(F.data.startswith("region_"), CargoState.from_region)
async def select_from_region(callback: CallbackQuery, state: FSMContext):
    region_id = int(callback.data.split("_")[1])
    await state.update_data(from_region=region_id)

    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{BASE_API_URL}/cargos/districts/{region_id}")
        districts = resp.json()

    await callback.message.edit_text(
        "Qaysi tuman/shahardan yuk jo'natiladi?",
        reply_markup=await district_kb(districts)
    )
    await state.set_state(CargoState.from_district)


@router.callback_query(F.data.startswith("district_"), CargoState.from_district)
async def select_from_district(callback: CallbackQuery, state: FSMContext):
    district_id = int(callback.data.split("_")[1])
    await state.update_data(from_district=district_id)

    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{BASE_API_URL}/cargos/regions/")
        regions = resp.json()

    await callback.message.answer(
        "Qaysi viloyatga yuboriladi?",
        reply_markup=await region_kb(regions)

    )
    await state.set_state(CargoState.to_region)


@router.callback_query(F.data.startswith("region"), CargoState.to_region)
async def select_to_region(callback: CallbackQuery, state: FSMContext):
    region_id = int(callback.data.split("_")[1])
    await state.update_data(to_region=region_id)

    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{BASE_API_URL}/cargos/districts/{region_id}")
        districts = resp.json()

    await callback.message.edit_text(
        "Qaysi tuman/shaharga yuk jo'natiladi?",
        reply_markup=await district_kb(districts)
    )
    await state.set_state(CargoState.to_district)


@router.callback_query(F.data.startswith("district_"), CargoState.to_district)
async def select_to_district(callback: CallbackQuery, state: FSMContext):
    district_id = int(callback.data.split("_")[1])
    await state.update_data(to_district=district_id)

    await callback.message.answer(
        "Yuk og'irligini kiriting(kg)",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(CargoState.weight)


@router.message(CargoState.weight)
async def select_weight(message: Message, state: FSMContext):
    weight = float(message.text)
    await state.update_data(weight=weight)

    await message.answer("Yuk haqida qo'shimcha ma'lumot:")

    await state.set_state(CargoState.description)


@router.message(CargoState.description)
async def select_description(message: Message, state: FSMContext):
    desc = message.text.strip()
    await state.update_data(description=desc)

    data = await state.get_data()

    async with httpx.AsyncClient() as client:
        from_location_resp = await client.post(
            f"{BASE_API_URL}/cargos/create-location/",
            json={
                "district": data["from_district"],
            }

        )
        from_location_id = from_location_resp.json().get("id")

        to_location_resp = await client.post(
            f"{BASE_API_URL}/cargos/create-location/",
            json={
                "district": data["to_district"],
            }
        )
        to_location_id = to_location_resp.json().get("id")

        cargo_resp = await client.post(
            f"{BASE_API_URL}/cargos/create-cargo/",
            json={
                "tg_id": message.from_user.id,
                "from_location":from_location_id,
                "to_location":to_location_id,
                "weight_kgs": data["weight"],
                "description": data["description"],
            }
        )
        cargo = cargo_resp.json()

    await message.answer("✅ Yuk muvaffaqiyatli qo‘shildi.")

    async with httpx.AsyncClient() as client:
        resp = await client.get(
            f"{BASE_API_URL}/cargos/{cargo['id']}",
            params={"tg_id": message.from_user.id}
        )
        cargo_data = resp.json()

    message_text = (
        f"📦 *Yuk tafsilotlari*\n\n"
        f"🚩 *Jo‘natish manzili:* {cargo_data['from_location']['district']['region']['name']}, "
        f"{cargo_data['from_location']['district']['name']}\n"
        f"🏁 *Borish manzili:* {cargo_data['to_location']['district']['region']['name']}, "
        f"{cargo_data['to_location']['district']['name']}\n\n"
        f"⚖️ *Og‘irligi:* {cargo_data['weight_kgs']} kg\n"
        f"📝 *Tavsif:* {cargo_data['description']}\n"
        f"📅 *Yaratilgan sana:* {cargo_data['created_at'][:10]} {cargo_data['created_at'][11:16]}"
    )

    await message.answer(message_text, parse_mode="Markdown", reply_markup=main_menu_kb())
    await state.clear()



