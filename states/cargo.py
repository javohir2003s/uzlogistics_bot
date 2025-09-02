from aiogram.fsm.state import StatesGroup, State

class CargoState(StatesGroup):
    from_region = State()
    from_district = State()
    from_location = State()
    to_region = State()
    to_district = State()
    to_location = State()
    cargo_type = State()
    weight = State()
    description = State()
    date_available = State()
    confirm = State()
