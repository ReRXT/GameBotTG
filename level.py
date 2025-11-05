from aiogram import Router
from aiogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command
from aiogram.utils.keyboard import CallbackData
from aiogram.fsm.context import FSMContext
from database import add_user_if_not_exists
from database import update_level
level_router = Router()

class LevelCallback(CallbackData, prefix="level"):
    id: int


levels = [
    {"id": 1, "level": "Легкий🟢 (1-50)"},
    {"id": 2, "level": "Средний🟠 (1-150)"},
    {"id": 3, "level": "Тяжелый🔴 (1-300)"},
    {"id": 4, "level": "Безумный🌀 (1-800)"}
]


# ✅ Создаём клавиатуру через генератор списков
kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=level["level"],
                callback_data=LevelCallback(id=level["id"]).pack()
            )
        ]
        for level in levels
    ]
)


def accept_kb():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Да"),
                KeyboardButton(text="Нет"),
            ]
        ],
        resize_keyboard=True
    )


@level_router.message(Command("start"))
async def start(message: Message):
    add_user_if_not_exists(message.from_user.id)
    await message.answer(
        "Привет! Это игра “Угадай число”! 🎯\n"
        "Выбери уровень сложности:",
        reply_markup=kb
    )

@level_router.callback_query(LevelCallback.filter())
async def change_level(callback: CallbackQuery, callback_data: LevelCallback, state: FSMContext):
    await callback.answer()
    user_id = callback.from_user.id
    update_level(user_id, callback_data.id)


    level_id = callback_data.id
    await state.update_data(level_id=level_id)

    LEVELS = {
        1: {"title": "Легкий", "max_num": 50},
        2: {"title": "Средний", "max_num": 150},
        3: {"title": "Сложный", "max_num": 300},
        4: {"title": "Безумный", "max_num": 800}
    }

    level_data = LEVELS[level_id]

    await callback.message.answer(
        f"✅ Выбран уровень: {level_data['title']}\n"
        f"🔢 Диапазон: 1 - {level_data['max_num']}\n\n"
        f"Начать игру?",
        reply_markup=accept_kb()
    )