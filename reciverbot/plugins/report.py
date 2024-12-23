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


@app.on_message(filters=filters.regex("Report") & filters.private & OwnerFilter())
async def report(client : Client, message : Message):
    from_user = message.from_user.id

    await client.send_message(from_user, "send message link: ", reply_markup=buttons.end_task())
    STEP[from_user] = 'Report'

@app.on_message(filters=filters.private & OwnerFilter() & StepFilter("Report"))
async def report_link(client : Client, message : Message):
    from_user = message.from_user.id
    message_text = message.text

    print(message)
    if message.forward_from_chat:
        channel_username = message.id
        message_id = message.forward_from_message_id
    if message.entities:
        message_text = message_text.replace("https://t.me/", "")
        channel_username = message_text.split("/")[0]
        message_id = message_text.split("/")[1]
    
    else:
        await message.reply_text('invalid post ;(', reply_markup=buttons.end_task())



    buttons = InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("reason1", callback_data="reason-1"),
            InlineKeyboardButton("reason2", callback_data="reason-2")]
        ]
    )

    await client.send_message(from_user, "select report reason", reply_markup=buttons)
    STEP[from_user] = ("report", channel_username, message_id)
    return

@app.on_callback_query(filters=filters.regex("reason") & OwnerFilter())
async def report_reason(client : Client, callback_query : CallbackQuery):
    from_user = callback_query.from_user.id
    channel_username, message_id = STEP[from_user][1], STEP[from_user][2]
    reason = callback_query.data.split("-")[1]

    await callback_query.message.delete()
    await client.send_message(from_user, "send report messages than click /done")
    STEP[from_user] = ("report_reason", channel_username, message_id, reason, [])
    return

@app.on_message(filters=filters.private & OwnerFilter() & StepFilter("report_reason"))
async def report_messages(client : Client, message : Message):
    text = message.text
    from_user = message.from_user.id
    channel_username, message_id = STEP[from_user][1], STEP[from_user][2]
    reason = STEP[from_user][3]
    messages : list = STEP[from_user][4]

    if message.text == "/done":
        if len(messages) == 0:
            await message.reply("not added any message yet")
            return
        await message.reply("messages added secssesfully\nnow send delay :")
        STEP[from_user] = ("report_messages", channel_username, message_id, reason, messages)
        return

    messages.append(text)
    await message.reply(f"message added\nreport_count={len(messages)}")
    STEP[from_user] = ("report_reason", channel_username, message_id, reason, messages)
    return

@app.on_message(filters=filters.private & OwnerFilter() & StepFilter("report_messages"))
async def report_delay(client : Client, message : Message):
    text = message.text
    from_user = message.from_user.id
    channel_username, message_id = STEP[from_user][1], STEP[from_user][2]
    reason = STEP[from_user][3]
    messages : list = STEP[from_user][4]

    if not text.isdigit():
        await message.reply("send number")
        return


    STEP[from_user] = "Home"

    accounts = get_accounts()
    account_count = len(accounts)
    await message.reply(f"reporting {account_count} accounts")

    for i, msg in enumerate(messages):
        account = accounts[i]
        proxy_id = account[1]
        proxy = get_account_proxy(proxy_id)
        session_string = account[0]

        c = Client("report", proxy=proxy, in_memory=True, session_string=session_string)
        async with c:
                r = await c.invoke(
                            Report(
                                peer= await c.resolve_peer(channel_username),
                                id=[int(message_id)],
                                option=b'',
                                message=msg
                            )
                            )
                print(r)

        await asyncio.sleep(random.randint(1, int(text)))

    await message.reply("report secssesfully")
    return

        
