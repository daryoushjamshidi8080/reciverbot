from reciverbot import app, STEP
from pyrogram import Client, filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from reciverbot.buttons import Buttons
from reciverbot.filters import StepFilter, OwnerFilter
from reciverbot.sql_helpers import insert_admin, get_admins_info, get_admin_list, delete_admin_from_db
        
        


# Object buttons 
buttons = Buttons()


@app.on_callback_query(filters.regex("add_admin$") & OwnerFilter() & StepFilter("Home"))
async def add_admin(client : Client, callback_query : CallbackQuery):
    from_user = callback_query.from_user.id
    await callback_query.message.reply_text('send admin username or user id:',reply_markup= buttons.end_task())
    STEP[from_user] = 'add_admin'
    return

@app.on_message(filters.private & OwnerFilter() & StepFilter("add_admin"))
async def add_admin_get_id(client : Client, message : Message):
    if message.text.startswith('@'):
        new_admin = await client.get_users(message.text)
        new_admin_id = new_admin.id
    elif message.text.isdigit():
        new_admin_id = message.text
    else:
        await message.reply_text('invalid user id or username')
        return
    if int(new_admin_id) in get_admin_list():
        await message.reply_text('user already admin', reply_markup=buttons.start_button())
        STEP[message.from_user.id] = "Home"
        return
    await message.reply_text('Select admin access level', reply_markup=InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("1-Admin", callback_data=f"add_admin_al-{new_admin_id}-1")],
            [InlineKeyboardButton("2-Super Admin", callback_data=f"add_admin_al-{new_admin_id}-2")]
        ]
    ))
    return

@app.on_callback_query(filters.regex("add_admin_al") & OwnerFilter() & StepFilter("add_admin"))
async def add_admin_get_access_level(client, callback_query):
    from_user = callback_query.from_user.id
    data = callback_query.data
    chat_id = data.split("-")[1]
    access_level = data.split("-")[2]
    insert_admin(chat_id, int(access_level)) # insert data to admins table
    await callback_query.message.reply_text('Added successfully', reply_markup=buttons.start_button())
    STEP[from_user] = "Home"
    await callback_query.message.delete()
    await app.send_message(chat_id, 'You have become an admin', reply_markup=buttons.start_button())
    return


@app.on_message(filters.regex('Admin') & filters.private & OwnerFilter())
async def admin(client : Client, message : Message):
    from_user = message.from_user.id
    admin_list = get_admins_info()
    admins_list_buttons = []
    for admin in admin_list:
        admins_list_buttons.append(
            [
                InlineKeyboardButton(admin["user_id"], callback_data="None"),
                InlineKeyboardButton("Super Admin" if admin["access_level"] == 2 else "Admin", callback_data="None"),
                InlineKeyboardButton("Delete", callback_data=f"delete_admin-{admin['user_id']}-notset")
            ]
        )
    admins_list_buttons.append(
        [InlineKeyboardButton('Add Admin', callback_data='add_admin')]
    )
    admins_list_buttons.append(
        [InlineKeyboardButton('Close', callback_data='close')]
    )
    await message.reply_text("Admins List", reply_markup=InlineKeyboardMarkup(admins_list_buttons))
    return


@app.on_callback_query(filters.regex("delete_admin") & OwnerFilter() & StepFilter("Home"))
async def delete_admin(client : Client, callback_query : CallbackQuery):
    from_user = callback_query.from_user.id
    status = callback_query.data.split("-")[2]
    admin_id = callback_query.data.split("-")[1]
    if status == "notset":
        await callback_query.edit_message_text(f"Are you sure you want to delete {admin_id}?", reply_markup=InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Yes", callback_data=f"delete_admin-{admin_id}-true")],
                [InlineKeyboardButton("No", callback_data=f"delete_admin-{admin_id}-false")]
            ]
        ))
        return
    elif status == "true":
        delete_admin_from_db(admin_id)
        await callback_query.edit_message_text(f"Deleted {admin_id} successfully", reply_markup=buttons.start_button())
        return
    elif status == "false":
        await callback_query.edit_message_text(f"Cancelled", reply_markup=buttons.start_button())
        return