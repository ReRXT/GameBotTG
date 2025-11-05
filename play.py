from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
import random
from database import add_attempts
from database import add_wins

play_router = Router()

# --- FSM состояния для игры ---
class GameState(StatesGroup):
    playing = State()


# ✅ словарь диапазонов уровней
LEVEL_RANGES = {
    1: 50,
    2: 150,
    3: 300,
    4: 800
}

@play_router.message(F.text == "Нет")
async def cancel_game(message: Message):
    await message.answer(
        "Выберите уровень еще раз через /start"
    )




@play_router.message(F.text == "Да")
async def start_game(message: Message, state: FSMContext):
    data = await state.get_data()

    level = data.get("level_id")
    if not level:
        return await message.answer("Сначала выберите уровень через /start")

    max_num = LEVEL_RANGES[level]
    secret_num = random.randint(1, max_num)

    # сохраняем число и уровень в FSM
    await state.update_data(secret=secret_num)

    await message.answer(
        f"Игра началась! 🔥\n"
        f"Я загадал число от 1 до {max_num}\n"
        f"Попробуй угадать:"
    )

    await state.set_state(GameState.playing)


@play_router.message(GameState.playing)
async def play(message: Message, state: FSMContext):
    if not message.text.isdigit():
        return await message.answer("❌ Введите число!")

    user_id = message.from_user.id
    num = int(message.text)
    data = await state.get_data()
    secret = data.get("secret")
    level = data.get("level_id")
    max_num = LEVEL_RANGES[level]

    if num < 1 or num > max_num:
        return await message.answer(f"Число должно быть от 1 до {max_num}")

    if num < secret:
        await message.answer("🔼 Загаданное число больше")
        add_attempts(user_id)
    elif num > secret:
        await message.answer("🔽 Загаданное число меньше")
        add_attempts(user_id)
    else:
        await message.answer("🎉 Ты угадал число! Поздравляю!\nВы можете посмотреть свою статистику через /stats")
        add_wins(user_id)
        await state.clear()  # Сброс игры