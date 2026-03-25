from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

from config import CHANNEL_LINK
from database.db import save_user, update_language
from utils.messages import messages

router = Router()


# =========================
# BUTTON TEXTS
# =========================
button_texts = {
    "uz": {
        "change": "🌐 Til o‘zgartirish",
        "channel": "📢 Kanalimiz"
    },
    "ru": {
        "change": "🌐 Изменить язык",
        "channel": "📢 Наш канал"
    },
    "kaa": {
        "change": "🌐 Tildi ózgertiw",
        "channel": "📢 Kanalımız"
    }
}


# =========================
# CHANGE LANGUAGE + CHANNEL BUTTON
# =========================
def change_language_button(lang: str):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=button_texts[lang]["change"],
                    callback_data="change_lang"
                )
            ],
            [
                InlineKeyboardButton(
                    text=button_texts[lang]["channel"],
                    url=CHANNEL_LINK
                )
            ]
        ]
    )


# =========================
# LANGUAGE SELECT KEYBOARD
# =========================
def language_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🇺🇿 O‘zbekcha",
                    callback_data="lang_uz"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🇷🇺 Русский",
                    callback_data="lang_ru"
                )
            ],
            [
                InlineKeyboardButton(
                    text="🇺🇿 Qaraqalpaqsha",
                    callback_data="lang_kaa"
                )
            ]
        ]
    )


# =========================
# SEND WELCOME FUNCTION
# =========================
async def send_welcome(callback: CallbackQuery, lang: str):
    await callback.bot.send_message(
        chat_id=callback.from_user.id,
        text=messages[lang]["welcome"],
        reply_markup=change_language_button(lang)
    )


# =========================
# SET LANGUAGE
# =========================
@router.callback_query(F.data.startswith("lang_"))
async def set_language(callback: CallbackQuery):
    await callback.answer()

    user_id = callback.from_user.id
    lang = callback.data.split("_")[1]

    # save database
    save_user(user_id, lang)
    update_language(user_id, lang)

    # delete previous message
    try:
        await callback.message.delete()
    except Exception:
        pass

    # send welcome with buttons
    await send_welcome(callback, lang)


# =========================
# CHANGE LANGUAGE BUTTON CLICK
# =========================
@router.callback_query(F.data == "change_lang")
async def change_lang(callback: CallbackQuery):
    await callback.answer()

    try:
        await callback.message.delete()
    except Exception:
        pass

    await callback.bot.send_message(
        chat_id=callback.from_user.id,
        text="🌐 Tilni tańlań / Tilni tanlang / Выберите язык",
        reply_markup=language_keyboard()
    )


# =========================
# REGISTER
# =========================
def register(dp):
    dp.include_router(router)