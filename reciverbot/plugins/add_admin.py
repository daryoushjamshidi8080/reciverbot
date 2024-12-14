from reciverbot import app, STEP
from pyrogram import Client, filters
from pyrogram.types import Message
from reciverbot.buttons import Buttons
from reciverbot.filters import StepFilter
from reciverbot.conversationManager import ConversationManager
        
        


# Object buttons 
buttons = Buttons()

#Object Filter
conversation_manager = ConversationManager()

#Object Filter
step_filter = StepFilter('add_admin')


@app.on_message((filters.regex('Add Admin') | step_filter) & filters.private)
async def add_admin(client, message):
    chat_id = message.chat.id


    if STEP[chat_id] == "add_admin": 
        print(conversation_manager.user_states)
        conversation_manager.clear_user_state(chat_id)
        print(conversation_manager.user_states)
        user = await client.get_users(message.text)
    else:
        STEP[chat_id] = 'add_admin'
        conversation_manager.set_user_state(chat_id, 'awaite_add_admin')
        await message.reply_text('send user name admin:')

    