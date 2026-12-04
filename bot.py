import os
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Настраиваем логирование, чтобы видеть, что происходит
logging.basicConfig(level=logging.INFO)

# Создаем бота и диспетчер
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я бот для игры в Мафию. Я работаю! 🎉")

# Запуск бота
async def main():
    logging.info("Бот запускается...")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
