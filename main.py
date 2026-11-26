import asyncio
import logging
import sqlite3
import sys
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

# Bot tokening
TOKEN = "9096013576:AAEM_cKaKWZRMODoYEnncEX5CJV4wa3PY8g"

# Logger sozlamasi
logging.basicConfig(level=logging.INFO, stream=sys.stdout)

bot = Bot(token=TOKEN)
dp = Dispatcher()

# --- BAZA BILAN ISHLASH ---
def init_db():
    conn = sqlite3.connect("yuk.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            full_name TEXT
        )
    """)
    conn.commit()
    conn.close()

# --- START BUYrug'i ---
@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    user_id = message.from_user.id
    full_name = message.from_user.full_name
    
    # Foydalanuvchini bazaga saqlash
    conn = sqlite3.connect("yuk.db")
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO users (user_id, full_name) VALUES (?, ?)", (user_id, full_name))
    conn.commit()
    conn.close()
    
    await message.answer(f"Salom, {full_name}! `yuk-bot` ga xush kelibsiz. Botimiz faol ishlamoqda!")

# --- ASOSIY ISHGA TUSHIRISH ---
async def main():
    init_db()
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi!")
      
