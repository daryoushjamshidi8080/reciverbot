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

channel_id =  None
message_id = None

@app.on_message(filters=filters.regex("Step Report") & filters.private & OwnerFilter())
async def report(client : Client, message : Message):
    # global channel_id, message_id
    from_user = message.from_user.id

    await client.send_message(from_user, "send message link: ", reply_markup=buttons.end_task())
    STEP[from_user] = 'Report'

@app.on_message(filters=filters.private & OwnerFilter() & StepFilter("Report"))
async def report_link(client : Client, message : Message):
    from_user = message.from_user.id
    message_text = message.text

    try:    
        if message.entities:
            message_text = message_text.replace("https://t.me/", "")
            channel_username = message_text.split("/")[0]
            message_id = message_text.split("/")[1]
            await client.send_message(from_user, "select report reason", reply_markup=report_button.report_list_buttons())

        elif message.forward_from_chat:
            channel_username = message.forward_from_chat.username
            message_id = message.forward_from_message_id
            await client.send_message(from_user, "select report reason", reply_markup=report_button.report_list_buttons())

        else:
            await message.reply_text('invalid post ;(', reply_markup=buttons.end_task())
    except Exception as e:
        print(e)
        return

    chat =await app.get_chat(channel_username)
    channel_id = chat.id
    
    STEP[from_user] = ("report", message_id, channel_id)
    return

@app.on_callback_query(filters=filters.regex("reason") & OwnerFilter())
async def report_reason(client : Client, callback_query : CallbackQuery):
    from_user = callback_query.from_user.id
    reason = callback_query.data.split("_")[1]

    if reason == '4':
        await callback_query.message.edit_text('What is Wrong with this message?',reply_markup=report_button.Illegal_goods_button())
        return
    elif reason == '5':
        await callback_query.message.edit_text('What is Wrong with this message?',reply_markup=report_button.Illegal_adult_content_button())
        return
    elif reason == '6':
        await callback_query.message.edit_text('What is Wrong with this message?',reply_markup=report_button.personal_data_button())
        return
    elif reason == '8':
        await callback_query.message.edit_text('What is Wrong with this message?',reply_markup=report_button.Scam_or_spam_button())
        return
    elif reason == '0':
        await callback_query.message.edit_text("select report reason", reply_markup=report_button.report_list_buttons())
        return
    
    await callback_query.message.delete()
    await client.send_message(from_user, "send report messages than click /done")
    STEP[from_user] = ("report_reason", message_id, channel_id,reason, [])
    return

@app.on_message(filters=filters.private & OwnerFilter() & StepFilter("report_reason"))
async def report_messages(client : Client, message : Message):
    text = message.text
    from_user = message.from_user.id
    # message_link = STEP[from_user][1]
    
    message_id= STEP[from_user][1]
    channel_id= STEP[from_user][2]
    reason = STEP[from_user][3]

    messages : list = STEP[from_user][3]

    if message.text == "/done":
        if len(messages) == 0:
            await message.reply("not added any message yet")
            return
        await message.reply("messages added secssesfully\nnow send delay :")
        STEP[from_user] = ("report_messages", message_id, channel_id, reason, messages)
        return

    messages.append(text)
    await message.reply(f"message added\nreport_count={len(messages)}")
    STEP[from_user] = ("report_reason", message_id, channel_id, reason, messages)
    return

@app.on_message(filters=filters.private & OwnerFilter() & StepFilter("report_messages"))
async def report_delay(client : Client, message : Message):
    text = message.text
    from_user = message.from_user.id
    message_link = STEP[from_user][1]
    reason = STEP[from_user][2]
    messages : list = STEP[from_user][3]

    if not text.isdigit():
        await message.reply("send number")
        return

    
    STEP[from_user] = "Home"

    accounts = get_accounts()
    account_count = len(accounts)
    await message.reply(f"reporting {account_count} accounts")

    for i, msg in enumerate(messages):
        account = accounts[i]
        proxy_id = account[0]
        proxy = get_account_proxy(proxy_id)
        session_string = account[1]
        return

        c = Client("report", proxy=proxy, in_memory=True, session_string=session_string)
        async with c:
            try:
                await c.send_message("Majidem0on", "hello")
                r = await c.invoke(
                            Report(
                                peer=c.resolve_peer(channel_id),
                                id=[message_id],
                                option=b'',
                                messages=msg
                            )
                            )
                print(r)
            except Exception as e:
                print(e),
                continue
        await asyncio.sleep(random.randint(1, int(text)))

    await message.reply("report secssesfully")
    return

        
