from pyrogram.types import Message
from pyrogram import Client
from reciverbot import app


@app.on_message()
async def echo(client : Client, message: Message):
    await message.reply(message.text)
    return