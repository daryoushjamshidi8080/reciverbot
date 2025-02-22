from reciverbot import app, STEP, logger
from reciverbot.buttons import Buttons, MultiReportButton
from pyrogram import Client, filters
from pyrogram.types import Message, CallbackQuery
from reciverbot.filters import StepFilter, AdminFilter
from reciverbot.sql_helpers import get_accounts, get_account_proxy
import random
from pyrogram.raw.functions.messages import Report
import asyncio
from pyrogram.types import ReplyKeyboardRemove
from reciverbot.checkproxy import check_proxy


async def multi_report_func(session_string, proxy, msgs, reason, message_id, channel_id, delay ):

    # if proxy:
    #     c = Client("report", proxy=proxy, in_memory=True, session_string=session_string)
    # else:
    success = 0
    c = Client("report", in_memory=True, session_string=session_string)

    async with c:
        try:
            for msg in msgs:
                try:
                    result = await c.invoke(
                                Report(
                                    peer= await c.resolve_peer(channel_id),
                                    id=[int(message_id)],
                                    option=reason,
                                    message=msg
                                )
                                )
                    if " , " in delay:
                        min, max = delay.split(" , ")
                        z = random.randint(int(min), int(max))
                    if " ," in delay:
                        min, max = delay.split(" ,")
                        z = random.randint(int(min), int(max))
                    if ", " in delay:
                        min, max = delay.split(", ")
                        z = random.randint(int(min), int(max))
                    if "," in delay:
                        min, max = delay.split(",")
                        z = random.randint(int(min), int(max))
                    else:
                        z = random.randint(1, int(delay))
                    success += 1
                    await asyncio.sleep(z)
                    
                except Exception as e :
                    logger.error(f"An error occurred multi_report_func: {e}")
                    break
            return success
        except Exception as e :
            logger.error(f"An error occurred multi_report_func: {e}")


def run_async_in_thread(loop, coro):

    asyncio.set_event_loop(loop) 
    loop.run_until_complete(coro)  


#Object buttons 
buttons = Buttons()
#Object report button
report_button = MultiReportButton()



@app.on_message(filters.private & (filters.regex('Multi Report')) & AdminFilter(access_level=2))
async def multi_report(client, message):
    from_user = message.from_user.id

    STEP[from_user] = 'Multi_report'
    await client.send_message(from_user, "send message link or forward message: ", reply_markup=buttons.end_task())
    


@app.on_message(filters=filters.private & AdminFilter(access_level=2) & StepFilter("Multi_report"))
async def report_link_multi(cleint, message):
    from_user = message.from_user.id
    message_text = message.text
   
    if message.forward_from_chat:
        channel_username = message.forward_from_chat.username
        message_id = message.forward_from_message_id
        await app.send_message(from_user, "select report reason", reply_markup=report_button.report_list_buttons())

    elif message.entities:
        message_text = message_text.replace("https://t.me/", "")
        channel_username = message_text.split("/")[0]
        message_id = message_text.split("/")[1]
        await app.send_message(from_user, "select report reason", reply_markup=report_button.report_list_buttons())

    else:
        await message.reply_text('invalid post ;(', reply_markup=buttons.end_task())
        return

    chat =await app.get_chat(channel_username)
    channel_id = chat.id
    channel_id = channel_username
    
    STEP[from_user] = ("multi_report", message_id, channel_id)

    return


@app.on_callback_query(filters=filters.regex("Multireason") & AdminFilter(access_level=2))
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

    STEP[from_user] = ("multi_report_reason", message_id, channel_id,reason, [])

    return


@app.on_message(filters=filters.private & AdminFilter(access_level=2) & StepFilter("multi_report_reason"))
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
        await message.reply("messages added secssesfully\nnow send delay :\nsend number or min,max\nforexample: 10,20")

        STEP[from_user] = ("multi_report_messages", message_id, channel_id, reason, messages)

        return

    messages.append(text)
    await message.reply(f"message added\nreport_count={len(messages)}")

    STEP[from_user] = ("multi_report_reason", message_id, channel_id, reason, messages)

    return
@app.on_message(filters=filters.private & AdminFilter(access_level=2) & StepFilter("multi_report_messages"))
async def report_messages(client : Client, message : Message):
    text = message.text
    from_user = message.from_user.id

    message_id = STEP[from_user][1]
    channel_id = STEP[from_user][2]

    reason = STEP[from_user][3]
    messages : list = STEP[from_user][4]

    delay = text

    account_count = len(get_accounts())
    
    STEP[from_user] = ("multi_report_count_number", message_id, channel_id, reason, messages, delay)
    await message.reply(f"delay added secssesfully\nnow send account count for report :\naccount_count={account_count}")

    return



@app.on_message(filters=filters.private & AdminFilter(access_level=2) & StepFilter("multi_report_count_number"))
async def report_delay(client : Client, message : Message):
    text = message.text
    from_user = message.from_user.id

    message_id = STEP[from_user][1]
    channel_id = STEP[from_user][2]

    reason = STEP[from_user][3]
    messages : list = STEP[from_user][4]
    report_delay = STEP[from_user][5]


    if not text.isdigit():
        await message.reply("send number")
        return


    STEP[from_user] = "Home"

    accounts = get_accounts()
    if int(text) > len(accounts):
        await message.reply("not enough accounts")
        return

    accounts = accounts[:int(text)]
    account_count = len(accounts)
    await message.reply("🚀", reply_markup=buttons.start_button())

    m = await message.reply(f"""🚀Multi Report started 🚀
👥 Account count : {account_count}
💬 Messages count : {len(messages)}
⏳ Report delay : {report_delay}
⚠️ Reason : {reason.decode("utf-8")} 
""")
    try:
        tasks= []
        for account in accounts:
            session_string = account[0]
            # proxy_id = account[1]
            # proxy = get_account_proxy(proxy_id)
            # if not proxy:
            #     await client.send_message(from_user, "befor start report check your accounts status", reply_markup=buttons.start_button())
            #     return
            # _, proxy = await check_proxy(proxy_id, session_string, time_to_wait=5)

            tasks.append(multi_report_func(session_string, 1, messages, reason, message_id, channel_id, report_delay))
        result = await asyncio.gather(*tasks)

        await m.reply_text(f"""🚀Multi Report Completed 🚀
👥 Account count : {account_count}
💬 Messages count : {len(messages)}
⏳ Report delay : {report_delay}
✅ success report count : {sum(result)}
❌ Failed report count : {(len(messages) * account_count) - sum(result)}
⚠️ Reason : {reason.decode("utf-8")} 
""", reply_markup=buttons.start_button())
    except Exception as e :
        logger.error(f"An error occurred multi_report: {e}")