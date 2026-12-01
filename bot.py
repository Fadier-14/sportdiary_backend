import asyncio
import os
import logging
import time
import sqlite3
from datetime import datetime
from aiogram import F
import aiosqlite
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
import threading
from datetime import date
from aiogram.filters import CommandStart
from dotenv import load_dotenv
from os import getenv
from aiogram import Bot, Dispatcher, types
from pyexpat.errors import messages
from datetime import datetime, timedelta

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")


bot = Bot(token=TOKEN)
dp = Dispatcher()


async def _work():
    today = date.today().isoformat()
    t_now = datetime.now()
    time_now_plus_1h = (t_now + timedelta(hours=1)).strftime("%H:%M")
    conn = sqlite3.connect("sportdiary_bot.db")
    cur = conn.cursor()
    cur.execute(
                "SELECT name, time, exercise, user_id from planned_trainings WHERE data = ?", (today,)
    )
    rows = cur.fetchall()
    traing_info = []
    for row in rows:
        traing_info.append({
            "name": row[0],
            "time": row[1],
            "exercise": row[2],
            "user_id": row[3]
        })
    for v in traing_info:
        if time_now_plus_1h == v["time"]:
            await bot.send_message(chat_id=v["user_id"], text=f"Через час тренировка!\n{v['name']}\nВремя: {v['time']}")
async def _timer():
    while True:
        await _work()
        await asyncio.sleep(60)


@dp.message(CommandStart())
async def start_day(message: types.Message, state: FSMContext):
    await message.answer("Привет! Я бот <спортивный дневник>")

print("SUUUUUUI")



async def main():
    asyncio.create_task(_timer())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
