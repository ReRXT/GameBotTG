#main.py
from aiogram import Bot, Dispatcher, Router
from level import level_router
from aiogram.types import Message
from play import play_router
import asyncio
import os
from aiogram.filters import Command
from database import get_stats
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("Не найден TOKEN в .env файле!")

bot = Bot(TOKEN)
dp = Dispatcher()
router = Router()
dp.include_router(router)
dp.include_router(level_router)
dp.include_router(play_router)

@router.message(Command("stats"))
async def stats(message: Message):
    level, attempts, wins = get_stats(message.from_user.id)
    await message.answer(
        f"📊Статистика:\n"
        f"Уровень: {level}\n"
        f"Попыток: {attempts}\n"
        f"Побед: {wins}"
    )

async def main():
    print("Бот готов к работе")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())