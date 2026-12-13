import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

# Замени на свой токен
API_TOKEN = 'ВАШ_ТОКЕН'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Отправь номер телефона, и я сделаю прямую ссылку на чат в Telegram."
    )

@dp.message()
async def generate_link(message: types.Message):
    user_input = message.text.strip()
    # Убираем лишние символы для проверки, но выводим как есть или форматируем
    cleaned = ''.join(c for c in user_input if c.isdigit() or c == '+')


    if cleaned:
        await message.answer(f"Ссылка: https://t.me/{cleaned.lstrip('+')}")
    else:
        await message.answer("Пожалуйста, введи корректный номер.")