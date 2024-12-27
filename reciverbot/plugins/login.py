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
    print(1)

    if "api_id_hash.txt" not in os.listdir():
        api_id = API_ID
        api_hash = API_HASH
        # await app.send_message(from_user, "API NOT FOUND")
        # return
    else:
        with open("api_id_hash.txt", "r") as f:
            api_id_hash = f.read().split("\n")
        if len(api_id_hash) == 0:
            await app.send_message(from_user, "API NOT FOUND")
            return
        api_id, api_hash = random.choice(api_id_hash).split(":")

    print(2)

    proxy_count_varible = proxy_count()
    if proxy_count_varible == "error":
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: proxy_count_varible")
        return

    if proxy_count_varible == 0:
        await app.send_message(from_user, "No proxies available", buttons.start_button())
        return
    print(3)
    proxy = get_proxy()
    print(4)
    if proxy == "error":
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: proxy")
        return
    print(5)
    proxy_id = proxy[0]
    proxy = proxy[1]
    print(6)
    if "device.txt" not in os.listdir():
        device_model = "pixel 5"
    else :
        with open("device.txt", "r") as f:
            device_models = f.read().split("\n")
        device_model = random.choice(device_models) if len(device_models) > 0 else "Pixel 5"
    print(7)
    app_version = f"{random.randint(1, 10)}.{random.randint(1, 10)}.{random.randint(1, 10)}"
    system_version = f"{random.randint(1, 10)}.{random.randint(1, 10)}.{random.randint(1, 10)}"
    print(8)
    try:
        print(9)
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
        print(10)
        await asyncio.wait_for(client.connect(), 12)
        print(11)
        sent_code_info = await client.send_code(phone_number)
        print(12)
        await app.send_message(from_user, "Send login code", reply_markup=buttons.end_task())

        STEP[from_user] = ("login_code", sent_code_info.phone_code_hash, client, phone_number, proxy_id)

    except asyncio.TimeoutError:
        print(13)
        del_proxy = delete_proxy('0', proxy_id=proxy_id)
        print(14)
        if del_proxy == "error":    
            print(15)
            await app.send_message(from_user, "An error occurred check error log file")
            logger.error(f"An error occurred: del_proxy")
            return
        print(16)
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
    client = STEP[from_user][2]
    phone_number = STEP[from_user][3]
    phone_number = phone_number[1:] if phone_number.startswith("+") else phone_number
    proxy_id = STEP[from_user][4]
    code = message.text

    STEP[from_user] = "Home"

    try:
        await client.sign_in(str(phone_number), phone_code_hash, code)
        await client.disconnect()
        async with client:
            session_string = await client.export_session_string()
        task = asyncio.create_task(after_login(client))
        await  asyncio.gather(task)

        country_code = phonenumbers.parse(phone_number if phone_number.startswith("+") else f"+{phone_number}").country_code
        insert_account(country_code, phone_number, session_string, proxy_id)
        await message.reply("Account added successfully")
        
    except SessionPasswordNeeded:
            await app.send_message(from_user, "Send account password", reply_markup=buttons.end_task())
            STEP[from_user] = ("login_password", client, phone_number, proxy_id)

    except PhoneCodeInvalid:
            await app.send_message(from_user, "Invalid code send correct code", reply_markup=buttons.end_task())

    except Exception as e:
        await app.send_message(from_user, "An error occurred check error log file")
        logger.error(f"An error occurred: {e}")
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

    STEP[from_user] = "Home"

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
    
    except Exception as e:
        await app.send_message(from_user, "An error occurred (login password) check error log file")
        logger.error(f"An error occurred: {e} login password")
    
    finally:
        return
    

async def after_login(client : Client):
    try:
        await client.send_message("me", "Thats work!")
        await client.send_message(BOT_USERNAME, "new login")
        
        # await change_profile_photo(client)
        #(f_name, l_name), bio = await get_name(), await get_bio()

        #await client.update_profile(first_name=f_name, bio=bio, last_name=l_name)
        #await change_user_name(client)

    except Exception as e:
        logger.error(f"An error occurred: {e}, after login")


# change profile functions
# get new name
async def get_name():
    if "name.txt" not in os.listdir():
        logger.error("name.txt not found")
        name = "John Doe"
    else:
        with open("name.txt", "r") as f:
            names = f.read().split("\n")
        name = random.choice(names) if names[0] else "John Doe"
    f_name = name.split()[0]
    l_name = name.split()[1] if len(name.split()) > 1 else ""
    return f_name, l_name

# get new bio
async def get_bio():
    if "bio.txt" not in os.listdir():
        logger.error("bio.txt not found")
        choice = "I am a sleepy"
    else:
        with open("bio.txt", "r") as f:
            bios = f.read().split("\n")
        choice = random.choice(bios) if bios[0] else "I am a sleepy"
    if len(choice) > 70:
        choice = choice[:69]
    return choice

# create new username
async def get_username(startword=None):
    words = ["apple", "banana", "cat", "dog", "happy", "sad","house", "tree", "car", "book", "rain", "sun","cloud", "river", "mountain", "forest", "ocean", "sky","friend", "family", "school", "work", "music", "dance","read", "write", "learn", "play", "eat", "sleep","think", "feel", "see", "hear", "smell", "taste","big", "small", "hot", "cold", "long", "short","new", "old", "fast", "slow", "high", "low","up", "down", "left", "right", "in", "out","on", "off", "before", "after", "with", "without","beautiful", "ugly", "good", "bad", "funny", "serious","interesting", "boring", "easy", "difficult", "happy", "sad""technology", "innovation", "artificial intelligence", "machine learning","data science", "programming", "software", "hardware", "internet","website", "app", "cloud computing", "cybersecurity", "robotics","automation", "sustainability", "creativity", "imagination", "art","music", "literature", "history", "science", "philosophy", "psychology","sociology", "anthropology", "economics", "politics", "culture", "society","adventure", "exploration", "discovery", "mystery", "challenge", "achievement","courage", "determination", "resilience", "hope", "inspiration", "motivation","peace", "love", "happiness", "kindness", "compassion", "empathy","gratitude", "forgiveness", "understanding", "respect", "freedom", "justice"]
    end_word = startword if startword else random.choice(words)
    end_word = f"{end_word}_{random.choice(words)}"
    end_word = f"{end_word}_{random.choice([1,2,3,4,5,6,7,8,9,0])}"
    if len(end_word) > 32:
        end_word = end_word[:30]
        if end_word[-1] == "_":
            end_word = end_word[:-1]
    elif len(end_word) < 6:
        get_username(startword=end_word)
    return end_word

# change profile photo with client
async def change_profile_photo(client : Client):
    if "photos" not in os.listdir():
        os.mkdir("photos")
    if len(os.listdir('photos')) > 0:
        photo = random.choice(os.listdir('photos'))
        try:
            await client.set_profile_photo(photo=f"photos/{photo}")
        except:
            os.remove(f"photos/{photo}")
            logger.error(f"photo {photo} is removed")
            await change_profile_photo(client)

# change username with client
async def change_user_name(client : Client):
    username = await get_username()
    try:
        await client.invoke(functions.account.UpdateUsername(username=username))
    except Exception as e:
        logger.error(f"An error occurred change username: {e}")
        await change_user_name(client)