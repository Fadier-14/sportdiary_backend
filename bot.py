import asyncio
import os
import logging
from datetime import datetime
from aiogram import F
import aiosqlite
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from aiogram.filters import CommandStart
from dotenv import load_dotenv
from os import getenv
from aiogram import Bot, Dispatcher, types
from pyexpat.errors import messages

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")


bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_day(message: types.Message, state: FSMContext):
    await message.answer("Привет! Я бот <спортивный дневник>")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
