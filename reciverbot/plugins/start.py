from reciverbot import app, STEP
from pyrogram import Client, filters
from pyrogram.types import Message
from reciverbot.buttons import Buttons
from reciverbot.filters import AdminFilter





# Object buttons 
buttons = Buttons()
#admin filter
admin_filter = AdminFilter()



@app.on_message(filters.command("start") & filters.private & admin_filter)
async def start(client: Client, message: Message):
    from_user = message.from_user.id
    await message.reply("Hello!", reply_markup=buttons.start_button())
    STEP[from_user] = "Home"
