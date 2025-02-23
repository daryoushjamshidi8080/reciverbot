from reciverbot import app, STEP, logger
from pyrogram import Client, filters
from pyrogram.types import Message, CallbackQuery
from pyrogram.errors import SessionExpired, SessionRevoked, UserDeactivated, UserDeactivatedBan, AuthKeyUnregistered
from reciverbot.filters import StepFilter, AdminFilter
from reciverbot.checkproxy import check_proxy
from reciverbot.sql_helpers import get_accounts_statistics, delete_account, get_accounts
import phonenumbers
import os
import asyncio

async def check_accounts(session_string, proxy):
    proxy_status, _ = await check_proxy(proxy_id=proxy, session_string=session_string)
    
    if proxy_status == 1:
        proxy = _
        print(proxy)
        c = Client("__", session_string=session_string, in_memory=True, proxy=proxy)
    else:
        c = Client("__", session_string=session_string, in_memory=True)

    try:
        async with c:
            m = await c.send_message("me", "hello")
            await m.delete()
    except SessionExpired:
        await delete_account(session_string)
    except SessionRevoked:
        await delete_account(session_string)
    except UserDeactivated:
        await delete_account(session_string)
    except UserDeactivatedBan:
        await delete_account(session_string)
    except AuthKeyUnregistered:
        await delete_account(session_string)
    except Exception as e:
        logger.error(f"An error occurred check accounts: {e}")


@app.on_message(filters.private & filters.regex('Accounts') & AdminFilter(access_level=2) & StepFilter("Home"))
async def account_status(client : Client, message : Message):
    await account_status_func(client, message)
    return

@app.on_callback_query(filters.regex("account_status") & AdminFilter(access_level=2))
async def account_status(client : Client, callback_query : CallbackQuery):
    from_user = callback_query.from_user.id
    await account_status_func(client, callback_query.message)
    return

async def account_status_func(client : Client, message : Message):
    accounts = get_accounts_statistics()
    account_count = len(accounts)
    await message.reply(f"accounts: {account_count}")
    m = await message.reply(f"sending accounts list...")
    
    if account_count == 0:
        await message.reply("account list is empty")
        return

    txt = ""
    counter = 1
    phone_numbers_range = {}
    for account in accounts:
        account_id = account["id"]
        account_phone_number = account["phone_number"]
        country_code = phonenumbers.parse(f"+{account_phone_number}").country_code
        if country_code not in phone_numbers_range:
            phone_numbers_range[country_code] = 1
        else:
            phone_numbers_range[country_code] = phone_numbers_range[country_code] + 1
        txt += f"{account_id}) +{account_phone_number}\n"
        counter += 1
    with open("accounts.txt", "w", encoding="utf-16") as f:
        f.write(txt)
    caption = ""
    for country_code in phone_numbers_range:
        caption += f"+{country_code} : {phone_numbers_range[country_code]}\n"
    await message.reply_document("accounts.txt", caption=f"{caption}\naccount count: {counter-1}")
    os.remove("accounts.txt")
    await m.delete()
    await message.reply("checking accounts proxy status ...")

    tasks= []
    accounts = get_accounts()
    accounts_count_before_check = len(accounts)
    for account in accounts:
        session_string = account[0]
        proxy_id = account[1]
        tasks.append(check_accounts(session_string, proxy_id))
    await asyncio.gather(*tasks)

    accounts = get_accounts()
    accounts_count_after_check = len(accounts)
    await message.reply(f"accounts are ready\ndeleted accounts count: {accounts_count_before_check - accounts_count_after_check}")

    return
