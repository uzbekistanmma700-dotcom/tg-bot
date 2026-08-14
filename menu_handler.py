from aiogram import F, Router
from aiogram.types import CallbackQuery 

from buttons import menu_button



m_router = Router()

# ================= MENU INLINE =================

@m_router.callback_query(F.data == "Menu")
async def menu_inline(callback: CallbackQuery):
    await callback.message.answer(
        "Menu bo'limi",
        reply_markup=menu_button
    )
    await callback.answer()
