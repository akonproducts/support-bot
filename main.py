import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN
from database.db import create_tables

# Routers
from handlers.start import router as start_router
from handlers.language import router as language_router
from handlers.support import router as support_router
from handlers.admin import router as admin_router


# =========================
# Storage (MemoryStorage)
# =========================
storage = MemoryStorage()


# =========================
# Bot
# =========================
bot = Bot(token=BOT_TOKEN)


# =========================
# Dispatcher
# =========================
dp = Dispatcher(storage=storage)


# =========================
# Routers register
# =========================
dp.include_router(start_router)
dp.include_router(admin_router)
dp.include_router(support_router)
dp.include_router(language_router)


# =========================
# Startup
# =========================
async def on_startup():
    create_tables()

    # Telegram eski sessionlarni tozalash
    await bot.delete_webhook(drop_pending_updates=True)

    print("✅ Bot ishga tushdi")
    print("✅ MemoryStorage active")
    print("✅ Database active")


# =========================
# Shutdown
# =========================
async def on_shutdown():
    await bot.session.close()
    print("🛑 Bot to‘xtadi")


# =========================
# Main
# =========================
async def main():
    await on_startup()

    try:
        await dp.start_polling(bot)

    finally:
        await on_shutdown()


# =========================
# Run
# =========================
if __name__ == "__main__":
    asyncio.run(main())