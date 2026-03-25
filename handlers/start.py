from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from database.db import get_language, save_user
from utils.messages import messages
from handlers.language import language_keyboard, change_language_button


router = Router()


# =========================
# START COMMAND
# =========================
@router.message(CommandStart())
async def start_handler(message: Message):
    user_id = message.from_user.id

    lang = get_language(user_id)

    # =========================
    # NEW USER
    # =========================
    if lang is None:
        save_user(user_id)

        await message.answer(
            "🌐 Tilni tanlang",
            reply_markup=language_keyboard()
        )
        return

    # =========================
    # EXISTING USER
    # =========================
    await message.answer(
        messages[lang]["welcome"],
        reply_markup=change_language_button(lang)
    )


# =========================
# REGISTER
# =========================
def register(dp):
    dp.include_router(router)