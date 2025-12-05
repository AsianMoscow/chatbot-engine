# src/bot/main.py
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from bot.core.config import load_config
from bot.loader import ModuleLoader

logger = logging.getLogger(__name__)

async def main():
    logging.basicConfig(level=logging.INFO)
    cfg = load_config()  # читает .env
    bot = Bot(token=cfg.BOT_TOKEN, parse_mode="HTML")
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    
    # Загружаем модули
    loader = ModuleLoader(dp, cfg)
    loader.load_all("bot.modules")  # ищет пакеты в src/bot/modules/*
    
    # Доп. подготовка: команды, webhook (если нужно) и т.п.
    # Пример: регистрируем "help" и "start"
    @dp.message.register(commands=["start"])
    async def start_handler(message):
        await message.answer("Привет! Я модульный бот. Список команд: /help")
    
    @dp.message.register(commands=["help"])
    async def help_handler(message):
        await message.answer("Используй подключаемые модули. Админ: " + str(cfg.ADMIN_IDS))
    
    logger.info("Запускаем polling...")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
