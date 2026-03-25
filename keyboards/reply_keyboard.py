from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def reply_keyboard(user_id, lang="uz"):
    texts = {
        "uz": "✉️ Javob qaytarish",
        "ru": "✉️ Ответить",
        "kaa": "✉️ Juwap beriw"
    }

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=texts.get(lang, "✉️ Javob qaytarish"),
                    callback_data=f"reply_{user_id}"
                )
            ]
        ]
    )