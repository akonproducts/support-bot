from dotenv import load_dotenv
import os

# .env faylni yuklash
load_dotenv()

# Telegram bot token
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Admin ID
ADMIN_ID = os.getenv("ADMIN_ID")

# Redis URL (Railway uchun)
REDIS_URL = os.getenv("REDIS_URL")

# Kanal linki
CHANNEL_LINK = "https://t.me/akon_products"

# Tekshiruvlar
if not BOT_TOKEN:
    raise ValueError("❌ BOT_TOKEN topilmadi")

if not ADMIN_ID:
    raise ValueError("❌ ADMIN_ID topilmadi")

# int ga o'tkazish
ADMIN_ID = int(ADMIN_ID)