import asyncio
from utils.state import user_languages
from utils.messages import messages


async def close_chat(bot, user_id):
    await asyncio.sleep(120)

    lang = user_languages.get(user_id, "uz")

    await bot.send_message(
        user_id,
        messages[lang]["closed"]
    )