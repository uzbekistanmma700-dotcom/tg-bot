from aiogram import F, Router
from aiogram.types import (
    CallbackQuery
)
from inline import dasturlar_button_1

d_router = Router()


@d_router.callback_query(F.data == "dasturlar")
async def dasturlar(callback: CallbackQuery):
    await callback.message.answer(
        "Dasturlarimiz",
        reply_markup=dasturlar_button_1
    )
    await callback.answer()

