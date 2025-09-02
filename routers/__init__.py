from aiogram import Router
from routers import register, cargo, active_ads, main_menu


def get_routers() -> list[Router]:
    return [
        main_menu.router,
        register.router,
        cargo.router,
        active_ads.router,
    ]