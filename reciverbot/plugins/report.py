from reciverbot import app, STEP, logger
from reciverbot.buttons import Buttons, ReportButton
from pyrogram import Client, filters
from pyrogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup
from reciverbot.filters import OwnerFilter, StepFilter, AdminFilter
from reciverbot.sql_helpers import get_accounts, get_account_proxy
from pyrogram.raw.functions.messages import Report
from reciverbot.utils import progress_bar
from reciverbot.checkproxy import check_proxy
import asyncio
import traceback


#Object buttons 
buttons = Buttons()
#Object report button
report_button = ReportButton()


@app.on_message(filters=filters.regex("Report") & filters.private & AdminFilter(access_level=2))
async def report(client : Client, message : Message):
    from_user = message.from_user.id

    await client.send_message(from_user, "⚠️ Before report check your account status", reply_markup=InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("Account status", callback_data="account_status"),
                InlineKeyboardButton("Start report", callback_data="start_report")
            ]
        ]
    ))
    return


@app.on_callback_query(filters=filters.regex("start_report") & AdminFilter(access_level=2))
async def start_report(client : Client, callback_query : CallbackQuery):
    from_user = callback_query.from_user.id
    await client.send_message(from_user, "send message link or forward message: ", reply_markup=buttons.end_task())
    STEP[from_user] = 'Report'
    return

@app.on_message(filters=filters.private & AdminFilter(access_level=2) & StepFilter("Report"))
async def report_link(client : Client, message : Message):
    from_user = message.from_user.id
    message_text = message.text

    if "?single" in message_text:
        message_text = message_text.replace("?single", "")

    if message.forward_from_chat:
        channel_username = message.forward_from_chat.username
        message_id = message.forward_from_message_id
        await client.send_message(from_user, "select report reason", reply_markup=report_button.report_list_buttons())

    elif message.entities:
        message_text = message_text.replace("https://t.me/", "")
        channel_username = message_text.split("/")[0]
        message_id = message_text.split("/")[1]
        await client.send_message(from_user, "select report reason", reply_markup=report_button.report_list_buttons())


    
    else:
        await message.reply_text('invalid post ;(', reply_markup=buttons.end_task())
        return

    chat =await app.get_chat(channel_username)
    channel_id = chat.id
    channel_id = channel_username
    
    STEP[from_user] = ("report", message_id, channel_id)

    return

@app.on_callback_query(filters=filters.regex("reason") & AdminFilter(access_level=2))
async def report_reason(client : Client, callback_query : CallbackQuery):
    from_user = callback_query.from_user.id

    reason = callback_query.data.split("-")[1]
    message_id = STEP[from_user][1]
    channel_id = STEP[from_user][2]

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
    
    reason = f"{reason}:c"
    reason = reason.encode('utf-8')

    await callback_query.message.delete()
    await client.send_message(from_user, "send report messages than click /done")

    STEP[from_user] = ("report_reason", message_id, channel_id,reason, [])

    return

@app.on_message(filters=filters.private & AdminFilter(access_level=2) & StepFilter("report_reason"))
async def report_messages(client : Client, message : Message):
    text = message.text
    from_user = message.from_user.id

    message_id = STEP[from_user][1]
    channel_id = STEP[from_user][2]

    reason = STEP[from_user][3]
    messages : list = STEP[from_user][4]

    if message.text == "/done":
        if len(messages) == 0:
            await message.reply("not added any message yet")
            return
        await message.reply("messages added secssesfully\nnow send delay:")

        STEP[from_user] = ("report_messages", message_id, channel_id, reason, messages)

        return

    messages.append(text)
    await message.reply(f"message added\nreport_count={len(messages)}")

    STEP[from_user] = ("report_reason", message_id, channel_id, reason, messages)

    return

@app.on_message(filters=filters.private & AdminFilter(access_level=2) & StepFilter("report_messages"))
async def report_delay(client : Client, message : Message):
    text = message.text
    from_user = message.from_user.id

    message_id = STEP[from_user][1]
    channel_id = STEP[from_user][2]

    reason = STEP[from_user][3]
    messages : list = STEP[from_user][4]

    if not text.isdigit():
        await message.reply("send number")
        return
        

    STEP[from_user] = "Home"

    accounts = get_accounts()
    account_count = len(accounts)
    test_message = await message.reply("🚀", reply_markup=buttons.start_button())
    await asyncio.sleep(1)
    await test_message.delete()
    report_msg = await message.reply(f"""🚀 Report started 🚀
👥 Account count : {account_count} 
💬 Messages count : {len(messages)}
⏳ Report delay : {text}
⚠️ Reason : {reason.decode("utf-8")} 
""")
    success_report_count = 0
    unsuccess_report_count = 0
    total = len(messages) * account_count
    update_percent = total * 5 / 100
    update_count = 1

    for msg  in messages:
        for account in accounts:
            session_string = account[0]
            proxy_id = account[1]
            proxy = get_account_proxy(int(proxy_id))
            if not proxy:
                await client.send_message(from_user, "befor start report check your accounts status", reply_markup=buttons.start_button())
                return
            _, proxy = await check_proxy(proxy_id, session_string, time_to_wait=5)

            try:
                if proxy:
                    c = Client("report", proxy=proxy, in_memory=True, session_string=session_string)
                else:
                    c = Client("report", in_memory=True, session_string=session_string)

                async with c:
                        r = await c.invoke(
                                    Report(
                                        peer= await c.resolve_peer(channel_id),
                                        id=[int(message_id)],
                                        option=reason,
                                        message=msg
                                    )
                                    )
                success_report_count += 1
            except Exception as e:
                unsuccess_report_count += 1
                logger.error(f"Error while reporting message: {e}")

            try:
                if success_report_count + unsuccess_report_count > update_count * update_percent:
                    progress = await progress_bar(success_report_count+unsuccess_report_count, total)
                    await report_msg.edit_text(f"""⏳ Reporting... ⏳
👥 Account count : {account_count}
💬 Messages count : {len(messages)}
⏳ Report delay : {text}
⚠️ Reason : {reason.decode("utf-8")}
✅ Success report : {success_report_count}
❌ Unsuccess report : {unsuccess_report_count}
📊 Progress : {progress}
""")
                    update_count += 1
            except Exception as e:
                logger.error(f"Error while sending report message: {e}")
            await asyncio.sleep(int(text))


    await report_msg.edit_text(f"""✅ Report successfully completed ✅
👥 Account count : {account_count}
💬 Messages count : {len(messages)}
⏳ Report delay : {text}
⚠️ Reason : {reason.decode("utf-8")}
✅ Success report : {success_report_count}
❌ Unsuccess report : {unsuccess_report_count}
📊 Progress : 100% 
""")
    await message.reply("🚀")
    return

        
