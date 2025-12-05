# src/bot/modules/survey/survey.py
from aiogram import types
from aiogram import F

def setup(dp, cfg):
    @dp.message.register(commands=["survey"])
    async def begin(message: types.Message):
        await message.answer("Опрос: Как вам бот?\n1) Отлично\n2) Норм\n3) Плохо\nОтправьте цифру.")
    
    @dp.message.register(lambda msg: msg.text in ["1","2","3"])
    async def answer(msg: types.Message):
        choice = msg.text
        # тут можно сохранять в БД
        await msg.answer(f"Ваш ответ {choice} принят, спасибо!")
