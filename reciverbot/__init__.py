from pyrogram import Client
from decouple import config
import logging
import sqlite3

logging.basicConfig(format='[%(levelname) 5s/%(asctime)s] %(name)s: %(message)s',
                    level=logging.WARNING)

# Basics
API_ID = config('API_ID', default=None, cast=int)
API_HASH = config('API_HASH', default=None)
BOT_TOKEN = config('BOT_TOKEN', default=None)
OWNER = config('OWNER', default=None, cast=int)
STEP = {}

# start bot session
app = Client("reciverbot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# Create sqlite database
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS accounts (id INTEGER PRIMARY KEY AUTOINCREMENT, session_string TEXT,range TEXT, phone_number TEXT, proxy INTEGER)")
cursor.execute("CREATE TABLE IF NOT EXISTS proxies (id INTEGER PRIMARY KEY AUTOINCREMENT, proxy TEXT)")

conn.commit()
cursor.close()