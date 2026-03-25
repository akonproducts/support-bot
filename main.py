import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.redis import RedisStorage
from redis.asyncio import Redis

from config import BOT_TOKEN
from database.db import create_tables

# Routers
from handlers.start import router as start_router
from handlers.language import router as language_router
from handlers.support import router as support_router
from handlers.admin import router as admin_router


# =========================
# Redis connection
# =========================
redis = Redis(
    host="localhost",
    port=6379,
    db=0
)

storage = RedisStorage(redis=redis)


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
dp.include_router(language_router)   # language oxirida


# =========================
# Startup
# =========================
async def on_startup():
    create_tables()
    print("✅ Bot ishga tushdi")
    print("✅ Redis active")
    print("✅ Database active")


# =========================
# Shutdown
# =========================
async def on_shutdown():
    await bot.session.close()
    await redis.close()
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