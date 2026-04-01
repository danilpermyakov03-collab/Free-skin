import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

API_TOKEN = '8623890403:AAE1r-bjWdOIhz7Lag1ywVCBulfkSYoW84c'  # вставь свой токен

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Кнопка
start_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Получить бесплатный скин")]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! Нажми кнопку ниже, чтобы получить бесплатный скин 🎁",
        reply_markup=start_kb
    )

@dp.message(lambda message: message.text == "Получить бесплатный скин")
async def get_skin(message: types.Message):
    skin_name = "P250 | Sand Dune (самый дешевый скин)"

    await message.answer(f"🎉 Твой бесплатный скин: {skin_name}")

    link_kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(
                text="Получить второй бесплатный скин на сайте",
                url="https://example.com"
            )]
        ]
    )

    await message.answer(
        "🔥 Хочешь ещё один скин? Жми кнопку ниже:",
        reply_markup=link_kb
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())