from reciverbot import app, STEP
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from reciverbot.filters import StepFilter, AdminFilter, DataFilter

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

@app.on_callback_query(DataFilter("login_session") & AdminFilter() & StepFilter("login"))
async def login_session(client: Client, callback_query: CallbackQuery):
    from_user = callback_query.from_user.id
    await client.send_message(from_user, "Enter your session")
    return