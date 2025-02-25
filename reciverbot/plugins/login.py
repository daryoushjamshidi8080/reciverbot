from reciverbot import app, STEP, logger, API_HASH, API_ID, BOT_USERNAME
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from pyrogram.raw import functions
from reciverbot.filters import StepFilter, AdminFilter, DataFilter
from pyrogram.errors import AuthKeyUnregistered, PasswordHashInvalid, ApiIdInvalid, PhoneNumberBanned, PhoneNumberFlood, PhoneNumberInvalid, SessionPasswordNeeded, PhoneCodeExpired, PhoneCodeInvalid
from reciverbot.buttons import Buttons
import phonenumbers
from reciverbot.sql_helpers import insert_account, proxy_count, get_proxy, delete_proxy
import os
import random
import asyncio

buttons = Buttons()

android_phones = [
    "Samsung Galaxy S21",
    "Samsung Galaxy S21+",
    "Samsung Galaxy S21 Ultra",
    "Samsung Galaxy Z Fold 3",
    "Samsung Galaxy Z Flip 3",
    "Samsung Galaxy A52",
    "Samsung Galaxy A72",
    "Samsung Galaxy M32",
    "Samsung Galaxy F22",
    "Samsung Galaxy S22",
    "Samsung Galaxy S22+",
    "Samsung Galaxy S22 Ultra",
    "Samsung Galaxy Z Fold 4",
    "Samsung Galaxy Z Flip 4",
    "Samsung Galaxy A53",
    "Samsung Galaxy A73",
    "Samsung Galaxy M33",
    "Samsung Galaxy F23",
    "Samsung Galaxy S23",
    "Samsung Galaxy S23+",
    "Samsung Galaxy S23 Ultra",
    "Samsung Galaxy Z Fold 5",
    "Samsung Galaxy Z Flip 5",
    "Samsung Galaxy A54",
    "Samsung Galaxy A74",
    "Samsung Galaxy M34",
    "Samsung Galaxy F24",
    "Google Pixel 6",
    "Google Pixel 6 Pro",
    "Google Pixel 6a",
    "Google Pixel 7",
    "Google Pixel 7 Pro",
    "Google Pixel 7a",
    "Google Pixel 8",
    "Google Pixel 8 Pro",
    "Google Pixel 8a",
    "Google Pixel 9",
    "Google Pixel 9 Pro",
    "Google Pixel 9 Pro XL",
    "Google Pixel 9 Pro Fold",
    "OnePlus 9",
    "OnePlus 9 Pro",
    "OnePlus 9R",
    "OnePlus Nord 2",
    "OnePlus Nord CE 5G",
    "OnePlus 10 Pro",
    "OnePlus 10R",
    "OnePlus Nord 2T",
    "OnePlus Nord CE 2",
    "OnePlus 11",
    "OnePlus 11R",
    "OnePlus Nord 3",
    "OnePlus Nord CE 3",
    "OnePlus 12",
    "OnePlus 12R",
    "OnePlus Nord 4",
    "OnePlus Nord CE 4",
    "Xiaomi Mi 11",
    "Xiaomi Mi 11 Pro",
    "Xiaomi Mi 11 Ultra",
    "Xiaomi Mi 11 Lite",
    "Xiaomi Redmi Note 10",
    "Xiaomi Redmi Note 10 Pro",
    "Xiaomi Redmi Note 10S",
    "Xiaomi Mi 12",
    "Xiaomi Mi 12 Pro",
    "Xiaomi Mi 12 Ultra",
    "Xiaomi Redmi Note 11",
    "Xiaomi Redmi Note 11 Pro",
    "Xiaomi Redmi Note 11S",
    "Xiaomi Mi 13",
    "Xiaomi Mi 13 Pro",
    "Xiaomi Mi 13 Ultra",
    "Xiaomi Redmi Note 12",
    "Xiaomi Redmi Note 12 Pro",
    "Xiaomi Redmi Note 12S",
    "Oppo Find X3 Pro",
    "Oppo Find X3 Neo",
    "Oppo Find X3 Lite",
    "Oppo Reno6 Pro",
    "Oppo Reno6",
    "Oppo Find X5 Pro",
    "Oppo Find X5",
    "Oppo Reno7 Pro",
    "Oppo Reno7",
    "Oppo Find X6 Pro",
    "Oppo Find X6",
    "Oppo Reno8 Pro",
    "Oppo Reno8",
    "Vivo X60 Pro",
    "Vivo X60",
    "Vivo V21",
    "Vivo X70 Pro",
    "Vivo X70",
    "Vivo V23",
    "Vivo X80 Pro",
    "Vivo X80",
    "Vivo V25",
    "Vivo X90 Pro",
    "Vivo X90",
    "Vivo V27"
]


@app.on_message(filters.regex("End") & filters.private & AdminFilter() & (StepFilter("login_session") | StepFilter("login_phone") | StepFilter("login_code")))
async def end_task_login(app: Client, message: Message):
    from_user = message.from_user.id
    STEP[from_user] = "Home"
    await message.reply("You left the login section", reply_markup=buttons.start_button())

@app.on_message(filters.regex("Add Acount") & filters.private & AdminFilter() & StepFilter("Home"))
async def login(app: Client, message: Message):
    from_user = message.from_user.id
    await message.reply("Select login method", reply_markup=InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("Session", callback_data="login_session")],
            [InlineKeyboardButton("Phone number", callback_data="login_phone")]
        ]
    ))
    STEP[from_user] = "login"

@app.on_callback_query((DataFilter("login_session") | DataFilter("login_phone")) & AdminFilter() & StepFilter("login"))
async def selsect_login_method(app: Client, callback_query: CallbackQuery):
    from_user = callback_query.from_user.id
    if callback_query.data == "login_session":
        await app.send_message(from_user, "Send your sessions when finished click on End button", reply_markup=buttons.end_task())
        STEP[from_user] = "login_session"
    elif callback_query.data == "login_phone":
        await app.send_message(from_user, "Enter your phone number when finished click on End button", reply_markup=buttons.end_task())
        STEP[from_user] = "login_phone"
    return

@app.on_message(filters.private & AdminFilter() & StepFilter("login_session"))
async def login_session(app: Client, message: Message):

    from_user = message.from_user.id
    text = message.text

    proxy_count_varible = proxy_count()
    if proxy_count_varible == "error":
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: proxy_count_varible")
        return

    if proxy_count_varible == 0:
        await app.send_message(from_user, "No proxies available", buttons.start_button())
        return
    
    proxy = get_proxy()

    if proxy == "error":
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: proxy")
        return
    
    proxy_id = proxy[0]
    proxy = proxy[1]
    
    try:
        client = Client(
            "session",
            session_string=message.text,
            in_memory=True,
            proxy=proxy
        )
        async with client:
            info = await client.get_me()
            phone_number = info.phone_number
        country_code = phonenumbers.parse(f"+{phone_number}").country_code

        insert_account(country_code, phone_number, message.text, proxy_id)

        await message.reply("Login success", reply_markup=buttons.end_task())
            
    except AuthKeyUnregistered:
        await app.send_message(from_user, "Invalid session")
    except Exception as e:
        logger.error(f"An error occurred login session: {e}")

    return

@app.on_message(filters.private & AdminFilter() & StepFilter("login_phone"))
async def login_phone(app: Client, message: Message):
    from_user = message.from_user.id
    phone_number = message.text

    if "api_id_hash.txt" not in os.listdir():
        api_id = API_ID
        api_hash = API_HASH
    else:
        with open("api_id_hash.txt", "r") as f:
            api_id_hash = f.read().split("\n")
        if len(api_id_hash) == 0:
            await app.send_message(from_user, "API NOT FOUND")
            return
        api_id, api_hash = random.choice(api_id_hash).split(":")


    proxy_count_varible = proxy_count()
    if proxy_count_varible == "error":
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: proxy_count_varible")
        return

    if proxy_count_varible == 0:
        await app.send_message(from_user, "No proxies available", buttons.start_button())
        return
    
    proxy = get_proxy()

    if proxy == "error":
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: proxy")
        return
    
    proxy_id = proxy[0]
    proxy = proxy[1]

    if "device.txt" not in os.listdir():
        device_model = random.choice(android_phones)
    else :
        with open("device.txt", "r") as f:
            device_models = f.read().split("\n")
        device_model = random.choice(device_models) if len(device_models) > 0 else random.choice(android_phones)

    app_version = f"{random.randint(1, 10)}.{random.randint(1, 10)}.{random.randint(1, 10)}"
    system_version = f"{random.randint(1, 10)}.{random.randint(1, 10)}.{random.randint(1, 10)}"

    try:
        client = Client(
            f":memory:{phone_number}",
            api_id=api_id,
            api_hash=api_hash,
            in_memory=True,
            proxy=proxy,
            device_model=device_model,
            app_version=app_version,
            system_version=system_version
        )

        await asyncio.wait_for(client.connect(), 12)
        sent_code_info = await client.send_code(phone_number)
        await app.send_message(from_user, "Send login code", reply_markup=buttons.end_task())

        STEP[from_user] = ("login_code", sent_code_info.phone_code_hash, client, phone_number, proxy_id)

    except asyncio.TimeoutError:
        del_proxy = delete_proxy('0', proxy_id=proxy_id)
        if del_proxy == "error":
            await app.send_message(from_user, "An error occurred check error log file")
            logger.error(f"An error occurred: del_proxy")
            return
        await login_phone(app, message)
    
    except ApiIdInvalid:
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: ApiIdInvalid, phone number: {phone_number}, api_id: {api_id}, api_hash: {api_hash}")
        return

    except PhoneNumberBanned:
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: PhoneNumberBanned, phone number: {phone_number}, api_id: {api_id}, api_hash: {api_hash}")
        return

    except PhoneNumberFlood:
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: PhoneNumberFlood, phone number: {phone_number}, api_id: {api_id}, api_hash: {api_hash}")
        return

    except PhoneNumberInvalid:
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: PhoneNumberInvalid, phone number: {phone_number}, api_id: {api_id}, api_hash: {api_hash}")
        return

    except Exception as e:
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: {e}, phone number: {phone_number}, api_id: {api_id}, api_hash: {api_hash}")
        return
    
    return


@app.on_message(filters.private & AdminFilter() & StepFilter("login_code"))
async def login_code(app: Client, message: Message):
    from_user = message.from_user.id
    phone_code_hash = STEP[from_user][1]
    client : Client = STEP[from_user][2]
    phone_number = STEP[from_user][3]
    phone_number = phone_number[1:] if phone_number.startswith("+") else phone_number
    proxy_id = STEP[from_user][4]
    code = message.text

    STEP[from_user] = "login_phone"

    try:
        await client.sign_in(str(phone_number), phone_code_hash, code)
        session_string = await client.export_session_string()
        task = asyncio.create_task(after_login(client))
        await asyncio.gather(task)

        country_code = phonenumbers.parse(phone_number if phone_number.startswith("+") else f"+{phone_number}").country_code
        insert_account(country_code, phone_number, session_string, proxy_id)
        await message.reply("Account added successfully")
        await client.disconnect()
        
    except SessionPasswordNeeded:
            await app.send_message(from_user, "Send account password", reply_markup=buttons.end_task())
            STEP[from_user] = ("login_password", client, phone_number, proxy_id)

    except PhoneCodeInvalid:
            await app.send_message(from_user, "Invalid code send correct code", reply_markup=buttons.end_task())
            STEP[from_user] = ("login_code", phone_code_hash, client, phone_number, proxy_id)

    except Exception as e:
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: {e}")
        STEP[from_user] = ("login_code", phone_code_hash, client, phone_number, proxy_id)
    finally:
        return


@app.on_message(filters.private & AdminFilter() & StepFilter("login_password"))
async def login_password(app: Client, message: Message):
    from_user = message.from_user.id
    client : Client = STEP[from_user][1]
    phone_number = STEP[from_user][2]
    phone_number = phone_number[1:] if phone_number.startswith("+") else phone_number
    password = message.text
    proxy_id = STEP[from_user][3]

    STEP[from_user] = "login_phone"

    try:
        await client.check_password(password)

        session_string = await client.export_session_string()
        task = asyncio.create_task(after_login(client))
        await  asyncio.gather(task)

        country_code = phonenumbers.parse(phone_number if phone_number.startswith("+") else f"+{phone_number}").country_code
        insert_account(country_code, phone_number, session_string, proxy_id)
        await message.reply("Account added successfully")
        await client.disconnect()

    except PasswordHashInvalid:
        await app.send_message(from_user, "Password is incorrect send correct password", reply_markup=buttons.end_task())
        STEP[from_user] = ("login_password", client, phone_number, proxy_id)
    
    except Exception as e:
        await app.send_message(from_user, "An error occurred (login password) check error log file")
        logger.error(f"An error occurred: {e} login password")
        STEP[from_user] = ("login_password", client, phone_number, proxy_id)
    
    finally:
        return
    

async def after_login(client : Client):
    try:
        m = await client.send_message("me", f"{random.randint(1, 100)}")
        await asyncio.sleep(5)
        await m.delete()

    except Exception as e:
        logger.error(f"An error occurred: {e}, after login")