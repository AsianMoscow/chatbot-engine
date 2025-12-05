# src/bot/modules/shop/shop.py
from aiogram import types
import logging

logger = logging.getLogger(__name__)

def setup(dp, cfg):
    @dp.message.register(commands=["shop"])
    async def shop_handler(message: types.Message):
        await message.answer("Добро пожаловать в магазин! Выберите категорию:\n1) Товары\n2) Корзина\nОтправь /buy <id> чтобы купить.")
    
    @dp.message.register(commands=["buy"])
    async def buy_handler(message: types.Message):
        args = message.get_args()
        if not args:
            await message.answer("Укажи id товара: /buy <id>")
            return
        item_id = args.strip()
        # TODO: логика корзины/бд
        await message.answer(f"Добавил товар {item_id} в корзину (заглушка).")
