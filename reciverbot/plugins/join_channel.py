from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from reciverbot.filters import StepFilter, AdminFilter
from reciverbot.sql_helpers import get_accounts_count, get_accounts
from reciverbot.buttons import Buttons
from reciverbot.checkproxy import check_proxy
from reciverbot.utils import progress_bar
from reciverbot import app, STEP, logger
import json
import asyncio
import os

buttons = Buttons()

# Join channel
# get channel
@app.on_message(filters.private & AdminFilter(access_level=2) & StepFilter("Home") & filters.text & filters.regex("Join channel") & filters.incoming)
async def join_channel(client : Client, message : Message):
    text = message.text
    from_user = message.from_user.id
    await message.reply("Send me channel link: ", reply_markup=buttons.end_task())
    STEP[from_user] = "join_channel"
    return

@app.on_message(filters.private & AdminFilter(access_level=2) & StepFilter("join_channel") & filters.text & filters.incoming)
async def join_channel(client : Client, message : Message):
    channel_link = message.text
    from_user = message.from_user.id
    account_count = get_accounts_count()
    if account_count == 0:
        await message.reply("account list is empty", reply_markup=buttons.start_button())
        return
    await message.reply(f"Send me account count to join:\ntotal account count: {account_count}", reply_markup=buttons.end_task())
    STEP[from_user] = ("join_channel2", channel_link)
    return

# join to channel
@app.on_message(filters.private & AdminFilter(access_level=2) & StepFilter("join_channel2") & filters.text & filters.incoming)
async def join_channel2(client : Client, message : Message):
    from_user = message.from_user.id

    if not message.text.isdigit():
        await message.reply("send number")
        return
    account_count = int(message.text)

    channels_list = STEP[from_user][1].split("\n") # get channel that admin send
    if "data.json" not in os.listdir():
        with open("data.json", "w") as f:
            json.dump({}, f, indent=4)
    if get_accounts_count() < account_count:
        await message.reply("not enough accounts")
        return
    STEP[from_user] = "Home"
    await message.reply("...", reply_markup=buttons.start_button())
    thread_task(client, message, channels_list, account_count)

async def join_channel_func(client : Client, message : Message, channels : list, account_count : int):
    m = await message.reply("Joining accounts...")
    n = 0 # iterate number 
    success = {} 
    unsuccess = {}
    joined_befor = {}

    accounts = get_accounts(phone_number = True)
    total = len(accounts)
    update_percent = total * 5 / 100
    update_count = 1
    for channel in channels:
        success[channel] = 0
        unsuccess[channel] = 0
        joined_befor[channel] = 0
    with open("data.json", "r") as f:
        data : dict = json.load(f)
    for account in accounts: 
        if success[channel] == account_count:
            break
        n += 1
        session_string = account[0]
        proxy_id = account[1]
        phone_number = account[2]
        for channel in channels:
            if data.get(phone_number):
                if channel in data[phone_number]["channels"]:
                    joined_befor[channel] += 1
                    continue
            else:
                data[phone_number] = {"channels" : [], "bots" : []}
            try:
                # _, proxy = await check_proxy(proxy_id, session_string, time_to_wait=10)
                # if _ == 0 and proxy == "PROXY NOT FOUND":
                #     await message.reply(f"Proxy: {proxy}")
                #     return
                # if _ == 0 and proxy == "AUTH KEY DUPLICATED":
                #     raise "AUTH KEY DUPLICATED ERROR"
                # if proxy:
                #     client = Client("report", proxy=proxy, in_memory=True, session_string=session_string)
                # else:
                client = Client("report", in_memory=True, session_string=session_string)
                async with client:
                    joined_channel = await client.join_chat(channel)
                    channel_id = joined_channel.id
                    
                    success[channel] += 1
                    data[phone_number]["channels"].append(channel)
            except Exception as e:
                logger.error(f"An error occurred join channel: {e}")
                unsuccess[channel] += 1
        if success[channel] + unsuccess[channel] > update_count * update_percent:
            progress = await progress_bar(success[channel], account_count)
            msg = f"Joining channels\n\nall accounts : {account_count}"
            for channel in channels:
                msg += f"""
{channel}
success : {success[channel]}
unsuccess : {unsuccess[channel]}
joined before : {joined_befor[channel]}
"""
            msg += f"\n{progress}"
            await m.edit_text(msg)
            update_count += 1
    with open("data.json", "w") as f:
        json.dump(data, f, indent=4)
    msg = msg.replace("Joining channels", "Done! 👌")
    await m.edit_text(msg)
    await m.reply("👌")
    return

def thread_task(client: Client, message: Message, channels: list, account_count: int):
    loop = asyncio.get_event_loop()
    if loop.is_running():
        task = loop.create_task(join_channel_func(client, message, channels, account_count))
    else:
        asyncio.run(join_channel_func(client, message, channels, account_count))