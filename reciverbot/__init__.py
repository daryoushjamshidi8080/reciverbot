from pyrogram import Client
from decouple import config
import logging
import sqlite3
import sys


# Create logger
logger = logging.getLogger("reciverbot")
logger.setLevel(logging.INFO)

# Console Handler: Logs INFO to console
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.INFO)
console_formatter = logging.Formatter("[%(levelname)s - %(asctime)s] %(name)s: %(message)s")
console_handler.setFormatter(console_formatter)

# File Handler: Logs ERROR and CRITICAL to a file
file_handler = logging.FileHandler("error_logs.log", mode="a", encoding="utf-8")
file_handler.setLevel(logging.ERROR)
file_formatter = logging.Formatter("[%(levelname)s - %(asctime)s] %(name)s: %(message)s")
file_handler.setFormatter(file_formatter)

# Add handlers to the logger
logger.addHandler(console_handler)
logger.addHandler(file_handler)

logger.info("Logger is configured successfully.")

# Basics
API_ID = config('API_ID', default=None, cast=int)
API_HASH = config('API_HASH', default=None)
BOT_TOKEN = config('BOT_TOKEN', default=None)
OWNER = config('OWNER', default=None, cast=int)
BOT_USERNAME = config('BOT_USERNAME', default=None)
STEP = {}

# start bot session
app = Client("reciverbot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# Create sqlite database
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS accounts (id INTEGER PRIMARY KEY AUTOINCREMENT, session_string TEXT,range TEXT, phone_number TEXT, proxy INTEGER)")
cursor.execute("CREATE TABLE IF NOT EXISTS proxies (id INTEGER PRIMARY KEY AUTOINCREMENT, proxy TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS admins (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, access_level INTEGER)")

conn.commit()
cursor.close()