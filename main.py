import asyncio
import logging
import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton


BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID_RAW = os.getenv("ADMIN_ID")
DATABASE_PATH = os.getenv("DATABASE_PATH", "topchi.db")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is required")

try:
    ADMIN_ID = int(ADMIN_ID_RAW) if ADMIN_ID_RAW else None
except ValueError as exc:
    raise RuntimeError("ADMIN_ID must be a valid Telegram numeric user ID") from exc


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

MAIN_MENU = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🌐 Tarjimon"), KeyboardButton(text="🤖 AI yordamchi")],
        [KeyboardButton(text="🧠 Bilimdon"), KeyboardButton(text="🖼 Rasm o’qish")],
    ],
    resize_keyboard=True,
    input_field_placeholder="Kerakli xizmatni tanlang",
)


def init_db() -> None:
    """Create the users table if it does not exist yet."""
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                telegram_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                joined_at TEXT NOT NULL,
                last_seen_at TEXT NOT NULL
            )
            """
        )
        connection.commit()


def save_user(message: Message) -> None:
    """Insert a user or update their latest profile and activity time."""
    if not message.from_user:
        return

    now = datetime.now(timezone.utc).isoformat()
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.execute(
            """
            INSERT INTO users (telegram_id, username, first_name, joined_at, last_seen_at)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(telegram_id) DO UPDATE SET
                username = excluded.username,
                first_name = excluded.first_name,
                last_seen_at = excluded.last_seen_at
            """,
            (
                message.from_user.id,
                message.from_user.username,
                message.from_user.first_name,
                now,
                now,
            ),
        )
        connection.commit()


def get_user_count() -> int:
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        row = connection.execute("SELECT COUNT(*) FROM users").fetchone()
    return int(row[0]) if row else 0


@dp.message(CommandStart())
async def command_start(message: Message) -> None:
    save_user(message)
    await message.answer(
        "Assalomu alaykum! TOPCHI botiga xush kelibsiz.\n\n"
        "Kerakli xizmatni menyudan tanlang:",
        reply_markup=MAIN_MENU,
    )


@dp.message(Command("stats"))
async def command_stats(message: Message) -> None:
    save_user(message)
    if ADMIN_ID is None or not message.from_user or message.from_user.id != ADMIN_ID:
        await message.answer("Bu buyruq faqat administrator uchun mavjud.")
        return

    await message.answer(f"📊 TOPCHI statistikasi\n\n👥 Foydalanuvchilar: {get_user_count()} ta")


@dp.message(F.text == "🌐 Tarjimon")
async def translator(message: Message) -> None:
    save_user(message)
    await message.answer(
        "🌐 Tarjimon\n\nTarjima qilinadigan matnni yuboring.\n"
        "Hozircha bu bo‘lim demo rejimida ishlaydi."
    )


@dp.message(F.text == "🤖 AI yordamchi")
async def ai_assistant(message: Message) -> None:
    save_user(message)
    await message.answer(
        "🤖 AI yordamchi\n\nSavolingizni yozib yuboring.\n"
        "AI funksiyasi keyingi bosqichda ulanadi."
    )


@dp.message(F.text == "🧠 Bilimdon")
async def quiz(message: Message) -> None:
    save_user(message)
    await message.answer(
        "🧠 Bilimdon\n\nBilimingizni sinashga tayyormisiz?\n"
        "Savol-javoblar bo‘limi tez orada ishga tushadi."
    )


@dp.message(F.text == "🖼 Rasm o’qish")
async def image_reader(message: Message) -> None:
    save_user(message)
    await message.answer(
        "🖼 Rasm o‘qish\n\nRasm yuboring — undagi matnni o‘qish funksiyasi "
        "keyingi bosqichda ulanadi."
    )


@dp.message()
async def fallback(message: Message) -> None:
    save_user(message)
    await message.answer(
        "Menyudagi xizmatlardan birini tanlang yoki /start buyrug‘ini yuboring.",
        reply_markup=MAIN_MENU,
    )


async def main() -> None:
    init_db()
    logger.info("TOPCHI bot ishga tushmoqda")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("TOPCHI bot to‘xtatildi")
