import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import (
    Message,
    BotCommand,
    BotCommandScopeDefault,
)

from inline import inline_button, languange_button

from register_handler import r_router
from menu_handler import m_router
from dasturlar_handler import d_router

BOT_TOKEN = "8845509167:AAHB8TQYjVJfuWfdx-IFpAFVPGKQWkO4xu0"

bot = Bot(BOT_TOKEN)
dp = Dispatcher()


# ================= MENU COMMANDS =================

async def menu_commands():
    commands = [
        BotCommand(
            command="start",
            description="Botni ishga tushirish"
        ),
        BotCommand(
            command="help",
            description="Yordam"
        ),
        BotCommand(
            command="languange",
            description="Tillar"
        ),
    ]

    await bot.set_my_commands(
        commands,
        scope=BotCommandScopeDefault()
    )


# ================= COMMANDS =================

@dp.message(Command("start"))
async def start_command(message: Message):
    await message.answer(
        "Assalomu alaykum.\nBotimizga xush kelibsiz 😊",
        reply_markup=inline_button
    )


@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "Adminga murojaat qiling 👨🏻‍💻\n"
        "👤 @yuldoshov_sardor\n"
        "📞 +998994458287"
    )


@dp.message(Command("languange"))
async def language_command(message: Message):
    await message.answer(
        "Tilni tanlang",
        reply_markup=languange_button
    )


# ================= MAIN =================

async def main():
    await menu_commands()

    dp.include_router(r_router)
    dp.include_router(m_router)
    dp.include_router(d_router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    print("Bot is running...")
    asyncio.run(main())

