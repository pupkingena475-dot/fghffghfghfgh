from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🎲 Случайное число")],
            [KeyboardButton(text="😂 Шутка")],
        ],
        resize_keyboard=True,
    )
    return keyboard
