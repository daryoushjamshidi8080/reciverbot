from pyrogram.types import ReplyKeyboardMarkup

start_buttons = ReplyKeyboardMarkup(
    [
        [
            "Add Acount",
            "Send Message"
        ],
    ],
    resize_keyboard=True
)