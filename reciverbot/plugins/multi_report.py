from reciverbot import app, STEP
from reciverbot.buttons import Buttons, ReportButton
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from reciverbot.filters import OwnerFilter, StepFilter
from reciverbot.sql_helpers import get_accounts, get_account_proxy
import random
from pyrogram.raw.functions.messages import Report
import asyncio



#Object buttons 
buttons = Buttons()
#Object report button
report_button = ReportButton()





@app.on_message(filters.private & filters.regex('Multi Report'))
async def multi_report(client, message):
    accounts = get_accounts()
    
    messages = ['is phising']
    for i, msg in enumerate(messages):
        account = accounts[i]
        proxy_id = account[0]
        proxy = get_account_proxy(proxy_id)
        session_string = account[1]
    print(f'account: {account}')
    print(f'proxy:  {proxy_id}')
    print(f'proxy: {proxy}')
    print(f'sewtion: {session_string}')
