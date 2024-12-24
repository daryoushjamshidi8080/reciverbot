from reciverbot import app, STEP
from reciverbot.buttons import Buttons
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from reciverbot.filters import OwnerFilter, StepFilter
from reciverbot.sql_helpers import get_accounts, get_account_proxy
import random
from pyrogram.raw.functions.messages import Report
import asyncio





#Object buttons 
buttons = Buttons()

@app.on_message(filters.regex('End')& filters.private )
async def end_task(cleint, message):
    from_user = message.from_user.id


    STEP[from_user] = "Home"
    await message.reply_text('How can I help you?',reply_markup=buttons.start_button())

    return

@app.on_callback_query(filters.regex("close"))
async def close(client: Client, callback: CallbackQuery):
    await callback.message.delete()
    STEP[callback.from_user.id] = "Home"
    await callback.message.reply_text('How can I help you?',reply_markup=buttons.start_button())
