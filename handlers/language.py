from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

from handlers.support import user_languages
from database.db import save_user, update_language
from config import CHANNEL_LINK

router = Router()


# =========================
# TEXTS
# =========================
messages = {
    "uz": {
        "welcome": (
            "👋 Assalomu alaykum!\n\n"
            "Savollaringiz, taklif yoki muammoingizni yozib qoldiring.\n"
            "Support jamoamiz sizga imkon qadar tezroq javob beradi 📩"
        ),
        "change": "🌐 Til o‘zgartirish",
        "channel": "📢 Kanalimiz"
    },
    "ru": {
        "welcome": (
            "👋 Здравствуйте!\n\n"
            "Напишите ваш вопрос, предложение или проблему.\n"
            "Наша команда поддержки ответит вам как можно скорее 📩"
        ),
        "change": "🌐 Изменить язык",
        "channel": "📢 Наш канал"
    },
    "kaa": {
        "welcome": (
            "👋 Assalawma aleykum!\n\n"
            "Soraw, usınıs yamasa mashqalańızdı jazıp qaldırıń.\n"
            "Support komandamız sizge imkanı barınsha tez juwap beredi 📩"
        ),
        "change": "🌐 Tildi ózgertiw",
        "channel": "📢 Kanalımız"
    }
}


# =========================
# BUTTONS
# =========================
def change_language_button(lang: str):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=messages[lang]["change"],
                    callback_data="change_lang"
                )
            ],
            [
                InlineKeyboardButton(
                    text=messages[lang]["channel"],
                    url=CHANNEL_LINK
                )
            ]
        ]
    )


# =========================
# LANGUAGE KEYBOARD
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
                    text="Qaraqalpaqsha",
                    callback_data="lang_kaa"
                )
            ]
        ]
    )


# =========================
# SEND WELCOME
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

    user_languages[user_id] = lang
    save_user(user_id, lang)
    update_language(user_id, lang)

    try:
        await callback.message.delete()
    except Exception:
        pass

    await send_welcome(callback, lang)


# =========================
# CHANGE LANGUAGE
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
        text="🌐 Til tańlań / Til tanlang / Выберите язык",
        reply_markup=language_keyboard()
    )


# =========================
# REGISTER
# =========================
def register(dp):
    dp.include_router(router)