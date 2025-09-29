import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from db import init_db, add_user, get_inventory

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_TOKEN = os.getenv("ADMIN_TOKEN", "admin123")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Главное меню
main_kb = ReplyKeyboardMarkup(resize_keyboard=True)
main_kb.add(KeyboardButton("🌾 Посадить урожай"))
main_kb.add(KeyboardButton("🐓 Моя ферма"))
main_kb.add(KeyboardButton("🎒 Инвентарь"))

@dp.message(commands=["start"])
async def start_cmd(msg: types.Message):
    add_user(msg.from_user.id, msg.from_user.full_name)
    await msg.answer("Добро пожаловать в ферму! 🌱", reply_markup=main_kb)

@dp.message(lambda m: m.text == "🐓 Моя ферма")
async def my_farm(msg: types.Message):
    await msg.answer("Здесь пока пусто, но скоро у тебя появятся животные и поля!")

@dp.message(lambda m: m.text == "🎒 Инвентарь")
async def inventory(msg: types.Message):
    inv = get_inventory(msg.from_user.id)
    text = "🎒 Твой инвентарь:\n" + "\n".join([f"{item}: {qty}" for item, qty in inv.items()])
    await msg.answer(text)

@dp.message(commands=["admin"])
async def admin_cmd(msg: types.Message):
    if str(msg.get_args()).strip() == ADMIN_TOKEN:
        await msg.answer("🔑 Админ-режим активирован! Тут будут настройки игры.")
    else:
        await msg.answer("❌ Неверный ключ администратора.")

async def main():
    init_db()
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
