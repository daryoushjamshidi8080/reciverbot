from reciverbot import app, STEP
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from reciverbot.sql_helpers import proxy_count, add_proxy, delete_proxy, get_proxy_list, get_accounts_count_by_proxy
from reciverbot.buttons import Buttons
from reciverbot.filters import OwnerFilter, StepFilter
import os

buttons = Buttons()

@app.on_message(filters.regex("Proxy") & filters.private & OwnerFilter() & StepFilter("Home"))
async def proxy(client : Client, message : Message):
    from_user = message.from_user.id
    proxy = proxy_count()
    await message.reply_text(f"proxy count : {proxy}", reply_markup=buttons.proxy())
    return

@app.on_callback_query(filters.regex("add_proxy") & OwnerFilter() & StepFilter("Home"))
async def add_proxy_func(client : Client, callback : CallbackQuery):
    from_user = callback.from_user.id
    await client.send_message(from_user, "send your proxy list", reply_markup=buttons.end_task())
    STEP[from_user] = "add_proxy"
    return

@app.on_message(filters.private & OwnerFilter() & StepFilter("add_proxy"))
async def add_proxy_get_proxy(client : Client, message : Message):
    from_user = message.from_user.id
    text = message.text
    if not text:
        return
    if "\n" in text:
        text = text.replace("\n", " ")
    proxy_list = text.split(" ")
    for proxy in proxy_list:
        add_proxy(proxy)
    STEP[from_user] = "Home"
    await message.reply_text("proxy added successfully", reply_markup=buttons.start_button())
    return

@app.on_callback_query(filters.regex("remove_proxy") & OwnerFilter() & StepFilter("Home"))
async def delete_proxy_func(client : Client, callback : CallbackQuery):
    from_user = callback.from_user.id
    await client.send_message(from_user, "send your proxy list to delete", reply_markup=buttons.end_task())
    STEP[from_user] = "delete_proxy"
    return

@app.on_message(filters.private & OwnerFilter() & StepFilter("delete_proxy"))
async def delete_proxy_get_proxy(client : Client, message : Message):
    from_user = message.from_user.id
    text = message.text
    if "\n" in text:
        text = text.replace("\n", " ")
    proxy_list = text.split(" ")

    for proxy in proxy_list:
        delete_proxy(proxy)

    STEP[from_user] = "Home"
    await message.reply_text("proxy deleted successfully", reply_markup=buttons.start_button())
    return

@app.on_callback_query(filters.regex("reset_proxy_list") & OwnerFilter() & StepFilter("Home"))
async def reset_proxy_list(client : Client, callback : CallbackQuery):
    from_user = callback.from_user.id
    delete_proxy("all")
    await client.send_message(from_user, "proxy list reset successfully", reply_markup=buttons.start_button())
    STEP[from_user] = "Home"
    return

@app.on_callback_query(filters.regex("proxy_list") & OwnerFilter() & StepFilter("Home"))
async def proxy_list(client : Client, callback : CallbackQuery):
    from_user = callback.from_user.id
    await callback.message.reply("Sending proxy list ...")
    result = get_proxy_list()
    proxy_count = len(result)
    txt = ""
    for i in result:
        proxy = i["proxy"]
        proxy_id = i["id"]
        account_count = get_accounts_count_by_proxy(proxy_id)
        txt += f"{proxy} -> {account_count}\n"
    with open("proxy.txt", "w", encoding="utf-16") as f:
        f.write(txt)
    await callback.message.reply_document("proxy.txt", caption=f"proxy count: {proxy_count}")
    os.remove("proxy.txt")
    return