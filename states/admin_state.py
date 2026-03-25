from aiogram.fsm.state import State, StatesGroup


class AdminState(StatesGroup):
    waiting_broadcast = State()