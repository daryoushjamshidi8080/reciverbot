from reciverbot import app, STEP
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup
from reciverbot.filters import StepFilter, AdminFilter

@app.on_message(filters.regex("Add Acount") & filters.private & AdminFilter() & StepFilter("home"))
async def login(client: Client, message: Message):
    from_user = message.from_user.id
    await message.reply("Select login method", reply_markup=InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("Session", callback_data="login_session")],
            [InlineKeyboardButton("Phone number", callback_data="login_phone")]
        ]
    ))
    STEP[from_user] = "login"