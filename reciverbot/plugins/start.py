from reciverbot import app, STEP
from pyrogram import Client, filters
from pyrogram.types import Message
from reciverbot.buttons import start_buttons

@app.on_message(filters.command("start") & filters.private)
async def start(client: Client, message: Message):
    from_user = message.from_user.id
    await message.reply("Hello!", reply_markup=start_buttons)
    STEP[from_user] = "home"
