from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext

from config import ADMIN_ID
from database.db import get_users_count, get_all_users

from states.admin_state import AdminState

router = Router()


# =========================
# Admin keyboard
# =========================
def admin_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📢 Hammaga xabar yuborish",
                    callback_data="broadcast"
                )
            ],
            [
                InlineKeyboardButton(
                    text="📊 Statistika",
                    callback_data="stats"
                )
            ]
        ]
    )


# =========================
# Admin panel
# =========================
@router.message(Command("admin"))
async def admin_panel(message: Message):
    if message.from_user.id != ADMIN_ID:
        return

    await message.answer(
        "⚙️ Admin panel",
        reply_markup=admin_keyboard()
    )


# =========================
# Broadcast start
# =========================
@router.callback_query(lambda c: c.data == "broadcast")
async def broadcast_start(callback: CallbackQuery, state: FSMContext):
    if callback.from_user.id != ADMIN_ID:
        return

    await state.set_state(AdminState.waiting_broadcast)

    await callback.answer()

    await callback.message.answer(
        "✍️ Hammaga yuboriladigan xabarni yuboring"
    )


# =========================
# Stats
# =========================
@router.callback_query(lambda c: c.data == "stats")
async def stats_button(callback: CallbackQuery):
    if callback.from_user.id != ADMIN_ID:
        return

    count = get_users_count()

    await callback.answer()

    await callback.message.answer(
        f"📊 Foydalanuvchilar soni: {count}"
    )


# =========================
# Broadcast send
# =========================
@router.message(AdminState.waiting_broadcast)
async def send_broadcast(message: Message, state: FSMContext):
    if message.from_user.id != ADMIN_ID:
        return

    users = get_all_users()

    sent = 0

    for user in users:
        user_id = user[0]

        try:
            if message.photo:
                await message.bot.send_photo(
                    user_id,
                    photo=message.photo[-1].file_id,
                    caption=message.caption if message.caption else ""
                )

            elif message.video:
                await message.bot.send_video(
                    user_id,
                    video=message.video.file_id,
                    caption=message.caption if message.caption else ""
                )

            elif message.document:
                await message.bot.send_document(
                    user_id,
                    document=message.document.file_id,
                    caption=message.caption if message.caption else ""
                )

            else:
                await message.bot.send_message(
                    user_id,
                    message.text
                )

            sent += 1

        except:
            pass

    await state.clear()

    await message.answer(
        f"✅ Xabar {sent} ta foydalanuvchiga yuborildi"
    )


# =========================
# Register
# =========================
def register(dp):
    dp.include_router(router)