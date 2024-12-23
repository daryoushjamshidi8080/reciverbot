from pyrogram.types import ReplyKeyboardMarkup ,InlineKeyboardButton, InlineKeyboardMarkup


#General buttons
class Buttons:

    #Basic bot start buttons
    def start_button(self):
        start_buttons = ReplyKeyboardMarkup(
            [
                [
                    "Step Report",
                    "Multi Report"
                ],

                [
                    "Add Acount",
                    "Send Message",
                    "Add Admin"
                ],
            ],
            resize_keyboard=True
        )
        return start_buttons
    
    #end task button 
    def end_task(self):
        end_task_btn = ReplyKeyboardMarkup(
            [
                [
                    'End'
                ]
            ],resize_keyboard=True
        )
        return end_task_btn
    


#Report section buttons
class ReportButton:
    def report_list_buttons(self):
        button= InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("I don't like it", callback_data='reason_1')],
                [InlineKeyboardButton("Child abuse", callback_data='reason_2')],
                [InlineKeyboardButton("Violence", callback_data='reason_3')],
                [InlineKeyboardButton("Illegal goods", callback_data='reason_4')],
                [InlineKeyboardButton("Illegal adult content", callback_data='reason_5')],
                [InlineKeyboardButton("Personal datat", callback_data='reason_6')],
                [InlineKeyboardButton("Terrorism", callback_data='reason_7')],
                [InlineKeyboardButton("Scam or spam", callback_data='reason_8')],
                [InlineKeyboardButton("Copyright", callback_data='reason_9')],
                [InlineKeyboardButton("Other", callback_data='reason_a')],
                [InlineKeyboardButton("It’s not illegal, but must be taken down", callback_data='reason_b')]
            ]
        )

        return button
    
    def Illegal_goods_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Weapons", callback_data='reason_41')],
                [InlineKeyboardButton("Drugs", callback_data='reason_42')],
                [InlineKeyboardButton("Fake documents", callback_data='reason_43')],
                [InlineKeyboardButton("Counterfeir money", callback_data='reason_44')],
                [InlineKeyboardButton("Other goods", callback_data='reason_45')],
                [InlineKeyboardButton('Back', callback_data='reason_0')]
            ]
        )

        return button
    
    def Illegal_adult_content_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Child abuse", callback_data='reason_51')],
                [InlineKeyboardButton("Non-consensual sexual imagery", callback_data='reason_52')],
                [InlineKeyboardButton("Other illegal sexual content", callback_data='reason_53')],
                [InlineKeyboardButton('Back', callback_data='reason_0')]
            ]
        )

        return button
    
    def personal_data_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("private images", callback_data='reason_61')],
                [InlineKeyboardButton("Phone number", callback_data='reason_62')],
                [InlineKeyboardButton("Address", callback_data='reason_63')],
                [InlineKeyboardButton("Other personal information", callback_data='reason_64')],
                [InlineKeyboardButton('Back', callback_data='reason_0')]
            ]
        )

        return button
    def Scam_or_spam_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Phishing", callback_data='reason_81')],
                [InlineKeyboardButton("Impersonation", callback_data='reason_82')],
                [InlineKeyboardButton("Fraudulent sales", callback_data='reason_83')],
                [InlineKeyboardButton("Spam", callback_data='reason_84')],
                [InlineKeyboardButton('Back', callback_data='reason_0')]
            ]
        )

        return button