from reciverbot import app, STEP
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup
from reciverbot.buttons import Buttons
from reciverbot.filters import StepFilter, OwnerFilter
from reciverbot.sql_helpers import insert_admin, get_admin_list
        
        


# Object buttons 
buttons = Buttons()


#Object Filter
step_filter = StepFilter('add_admin')

#Object Owner
filter_Owner = OwnerFilter

@app.on_message((filters.regex('Add Admin') | step_filter) & filters.private & filter_Owner() )
async def add_admin(client, message):
    user_id = message.chat.id


    if STEP[user_id] == "add_admin": 


        if message.text == "End":# end task add admin
            STEP[user_id] = "Home"
            await message.reply_text('You left the admin section, you did not add any admin', reply_markup=buttons.start_button())
        else:

            try:
                chat = await client.get_users(message.text)
                chat_id = chat.id

                if chat_id in get_admin_list():#Admin inquiry
                    await message.reply_text('It already exists',reply_markup=buttons.start_button())
                else:
                    await app.send_message(user_id, "Select admin access level", reply_markup=InlineKeyboardMarkup(
                        [
                            [InlineKeyboardButton("1-Admin", callback_data=f"add_admin-{chat_id}-1")],
                            [InlineKeyboardButton("2-Super Admin", callback_data=f"add_admin-{chat_id}-2")]
                        ]
                    ))
                    
                STEP[user_id] = "Home"
                
            except:
                await message.reply_text('The user ID you sent does not exist! :(', reply_markup=buttons.end_task())
        
    else:
        STEP[user_id] = 'add_admin'
        await message.reply_text('send user name admin:',reply_markup= buttons.end_task())


@app.on_callback_query(filters.regex("add_admin") & filter_Owner())
async def add_admin(client, callback_query):
    from_user = callback_query.from_user.id
    data = callback_query.data
    chat_id = data.split("-")[1]
    access_level = data.split("-")[2]
    insert_admin(chat_id, int(access_level)) # insert data to admins table
    await callback_query.message.reply_text('Added successfully', reply_markup=buttons.start_button())
    await callback_query.message.delete()
    await app.send_message(chat_id, 'You have become an admin', reply_markup=buttons.start_button())
    return

@app.on_message((filters.regex('Add Admin')) & filters.private)
async def add_admin(client, message):
    await message.reply_text('You are not allowed to use this section')
    return