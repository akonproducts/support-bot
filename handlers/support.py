from aiogram import Router
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

import asyncio

from config import ADMIN_ID
from keyboards.reply_keyboard import reply_keyboard

from utils.messages import messages
from utils.state import user_timers, user_languages
from utils.timers import close_chat

from states.support_state import SupportState

from database.db import save_user, update_language, get_language


router = Router()


# =========================
# Language selection
# =========================
@router.callback_query(lambda c: c.data.startswith("lang_"))
async def set_language(callback: CallbackQuery):
    lang = callback.data.split("_")[1]
    user_id = callback.from_user.id

    user_languages[user_id] = lang

    save_user(user_id, lang)
    update_language(user_id, lang)

    await callback.answer()

    await callback.message.edit_text(
        messages[lang]["welcome"]
    )


# =========================
# Admin reply start
# =========================
@router.callback_query(lambda c: c.data.startswith("reply_"))
async def reply_start(callback: CallbackQuery, state: FSMContext):
    user_id = int(callback.data.split("_")[1])

    await state.set_state(SupportState.waiting_reply)
    await state.update_data(target_user=user_id)

    await callback.answer()

    await callback.message.answer(
        "✍️ Userga yuboriladigan javobni yozing yoki media yuboring:"
    )


# =========================
# Main support handler
# =========================
@router.message()
async def support_handler(message: Message, state: FSMContext):
    user = message.from_user

    # =====================
    # Ignore commands
    # =====================
    if message.text and message.text.startswith("/"):
        return

    # =====================
    # Load language
    # =====================
    if user.id not in user_languages:
        user_languages[user.id] = get_language(user.id)

    save_user(user.id, user_languages[user.id])

    # =====================
    # ADMIN FSM reply
    # =====================
    current_state = await state.get_state()

    if user.id == ADMIN_ID and current_state == SupportState.waiting_reply:
        data = await state.get_data()
        target_user = data.get("target_user")

        lang = user_languages.get(target_user, "uz")

        caption = (
            f"{messages[lang]['reply']}\n\n"
            f"{message.caption if message.caption else message.text if message.text else ''}"
        )

        if message.photo:
            await message.bot.send_photo(
                target_user,
                photo=message.photo[-1].file_id,
                caption=caption
            )

        elif message.video:
            await message.bot.send_video(
                target_user,
                video=message.video.file_id,
                caption=caption
            )

        elif message.document:
            await message.bot.send_document(
                target_user,
                document=message.document.file_id,
                caption=caption
            )

        elif message.voice:
            await message.bot.send_voice(
                target_user,
                voice=message.voice.file_id,
                caption=caption
            )

        elif message.audio:
            await message.bot.send_audio(
                target_user,
                audio=message.audio.file_id,
                caption=caption
            )

        elif message.sticker:
            await message.bot.send_sticker(
                target_user,
                sticker=message.sticker.file_id
            )

        else:
            await message.bot.send_message(
                target_user,
                caption
            )

        # timer reset
        if target_user in user_timers:
            user_timers[target_user].cancel()

        user_timers[target_user] = asyncio.create_task(
            close_chat(message.bot, target_user)
        )

        await state.clear()

        await message.answer("✅ Javob yuborildi")
        return

    # =====================
    # Admin normal message ignore
    # =====================
    if user.id == ADMIN_ID:
        return

    # =====================
    # Ignore language texts
    # =====================
    ignored_texts = [
        "🇺🇿 O‘zbekcha",
        "🇷🇺 Русский",
        "Qaraqalpaqsha"
    ]

    if message.text in ignored_texts:
        return

    # =====================
    # Cancel timer
    # =====================
    if user.id in user_timers:
        user_timers[user.id].cancel()

    # =====================
    # Universal content
    # =====================
    content = (
        message.text
        if message.text
        else message.caption
        if message.caption
        else "No text"
    )

    text = (
        f"📩 New Support Request\n\n"
        f"👤 Name: {user.full_name}\n"
        f"🆔 ID: {user.id}\n"
        f"📱 Username: @{user.username if user.username else 'no username'}\n\n"
        f"💬 Message:\n{content}"
    )

    # =====================
    # USER -> ADMIN media
    # =====================
    if message.photo:
        await message.bot.send_photo(
            ADMIN_ID,
            photo=message.photo[-1].file_id,
            caption=text,
            reply_markup=reply_keyboard(user.id)
        )

    elif message.video:
        await message.bot.send_video(
            ADMIN_ID,
            video=message.video.file_id,
            caption=text,
            reply_markup=reply_keyboard(user.id)
        )

    elif message.document:
        await message.bot.send_document(
            ADMIN_ID,
            document=message.document.file_id,
            caption=text,
            reply_markup=reply_keyboard(user.id)
        )

    elif message.voice:
        await message.bot.send_voice(
            ADMIN_ID,
            voice=message.voice.file_id,
            caption=text,
            reply_markup=reply_keyboard(user.id)
        )

    elif message.audio:
        await message.bot.send_audio(
            ADMIN_ID,
            audio=message.audio.file_id,
            caption=text,
            reply_markup=reply_keyboard(user.id)
        )

    elif message.sticker:
        await message.bot.send_sticker(
            ADMIN_ID,
            sticker=message.sticker.file_id
        )

        await message.bot.send_message(
            ADMIN_ID,
            text,
            reply_markup=reply_keyboard(user.id)
        )

    else:
        await message.bot.send_message(
            ADMIN_ID,
            text,
            reply_markup=reply_keyboard(user.id)
        )

    # =====================
    # User accepted
    # =====================
    lang = user_languages.get(user.id, "uz")

    await message.answer(
        messages[lang]["accepted"]
    )


# =========================
# Register
# =========================
def register(dp):
    dp.include_router(router)