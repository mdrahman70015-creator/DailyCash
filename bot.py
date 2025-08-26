import asyncio
from aiogram import Bot, Dispatcher, types

API_TOKEN = "8123923399:AAE1X8iZdUFuMUEuHg0NWfimJ4Tpq8X22bI

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(commands=['start'])
async def send_welcome(message: types.Message):
    await message.reply("হ্যালো! আমি আপনার Telegram Bot 🤖")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
