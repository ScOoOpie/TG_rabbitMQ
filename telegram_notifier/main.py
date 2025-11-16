from os import getenv
from aiogram import Dispatcher, Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
import asyncio
import logging
from faststream.rabbit import RabbitBroker
from aiogram.types import Message

broker = RabbitBroker()


TOKEN = getenv("BOT_TOKEN")


dp = Dispatcher()
bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))


@broker.subscriber("orders")
async def handle_orders(data: str):
    await bot.send_message(text=data,chat_id=...)




async def main():
    async with broker:
        await broker.start()
        
        await dp.start_polling(bot)

if __name__ == "__main__":
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())

