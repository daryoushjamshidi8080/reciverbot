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
                    "Admin"
                ],
                [
                    "Proxy",
                    "Accounts"
                ],
                # [
                #     "Join channel",
                #     "Leave channel"
                # ]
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
    
    def proxy(self):
        proxy_btn = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Add Proxy", callback_data='add_proxy')],
                [InlineKeyboardButton("Remove Proxy", callback_data='remove_proxy')],
                [InlineKeyboardButton("Proxy List", callback_data='proxy_list')],
                [InlineKeyboardButton("Reset Proxy List", callback_data='reset_proxy_list')],
                [InlineKeyboardButton('Close', callback_data='close')]
            ]
        )
        return proxy_btn
    

#Report section buttons
class MultiReportButton:
    def report_list_buttons(self):
        button= InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("I don't like it", callback_data='Multireason-1')],
                [InlineKeyboardButton("Child abuse", callback_data='Multireason-2')],
                [InlineKeyboardButton("Violence", callback_data='Multireason-3')],
                [InlineKeyboardButton("Illegal goods", callback_data='Multireason-4')],
                [InlineKeyboardButton("Illegal adult content", callback_data='Multireason-5')],
                [InlineKeyboardButton("Personal datat", callback_data='Multireason-6')],
                [InlineKeyboardButton("Terrorism", callback_data='Multireason-7')],
                [InlineKeyboardButton("Scam or spam", callback_data='Multireason-8')],
                [InlineKeyboardButton("Copyright", callback_data='Multireason-9')],
                [InlineKeyboardButton("Other", callback_data='Multireason-a')],
                [InlineKeyboardButton("It’s not illegal, but must be taken down", callback_data='Multireason-b')]
            ]
        )

        return button
    
    def Illegal_goods_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Weapons", callback_data='Multireason-41')],
                [InlineKeyboardButton("Drugs", callback_data='Multireason-42')],
                [InlineKeyboardButton("Fake documents", callback_data='Multireason-43')],
                [InlineKeyboardButton("Counterfeir money", callback_data='Multireason-44')],
                [InlineKeyboardButton("Other goods", callback_data='Multireason-45')],
                [InlineKeyboardButton('Back', callback_data='Multireason-0')]
            ]
        )

        return button
    
    def Illegal_adult_content_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Child abuse", callback_data='Multireason-51')],
                [InlineKeyboardButton("Non-consensual sexual imagery", callback_data='Multireason-52')],
                [InlineKeyboardButton("Other illegal sexual content", callback_data='Multireason-53')],
                [InlineKeyboardButton('Back', callback_data='Multireason-0')]
            ]
        )

        return button
    
    def personal_data_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("private images", callback_data='Multireason-61')],
                [InlineKeyboardButton("Phone number", callback_data='Multireason-62')],
                [InlineKeyboardButton("Address", callback_data='Multireason-63')],
                [InlineKeyboardButton("Other personal information", callback_data='Multireason-64')],
                [InlineKeyboardButton('Back', callback_data='Multireason-0')]
            ]
        )

        return button
    def Scam_or_spam_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Phishing", callback_data='Multireason-81')],
                [InlineKeyboardButton("Impersonation", callback_data='Multireason-82')],
                [InlineKeyboardButton("Fraudulent sales", callback_data='Multireason-83')],
                [InlineKeyboardButton("Spam", callback_data='Multireason-84')],
                [InlineKeyboardButton('Back', callback_data='Multireason-0')]
            ]
        )

        return button
    

class ReportButton:
    def report_list_buttons(self):
        button= InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("I don't like it", callback_data='reason-1')],
                [InlineKeyboardButton("Child abuse", callback_data='reason-2')],
                [InlineKeyboardButton("Violence", callback_data='reason-3')],
                [InlineKeyboardButton("Illegal goods", callback_data='reason-4')],
                [InlineKeyboardButton("Illegal adult content", callback_data='reason-5')],
                [InlineKeyboardButton("Personal datat", callback_data='reason-6')],
                [InlineKeyboardButton("Terrorism", callback_data='reason-7')],
                [InlineKeyboardButton("Scam or spam", callback_data='reason-8')],
                [InlineKeyboardButton("Copyright", callback_data='reason-9')],
                [InlineKeyboardButton("Other", callback_data='reason-a')],
                [InlineKeyboardButton("It’s not illegal, but must be taken down", callback_data='reason-b')]
            ]
        )

        return button
    
    def Illegal_goods_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Weapons", callback_data='reason-41')],
                [InlineKeyboardButton("Drugs", callback_data='reason-42')],
                [InlineKeyboardButton("Fake documents", callback_data='reason-43')],
                [InlineKeyboardButton("Counterfeir money", callback_data='reason-44')],
                [InlineKeyboardButton("Other goods", callback_data='reason-45')],
                [InlineKeyboardButton('Back', callback_data='reason-0')]
            ]
        )

        return button
    
    def Illegal_adult_content_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Child abuse", callback_data='reason-51')],
                [InlineKeyboardButton("Non-consensual sexual imagery", callback_data='reason-52')],
                [InlineKeyboardButton("Other illegal sexual content", callback_data='reason-53')],
                [InlineKeyboardButton('Back', callback_data='reason-0')]
            ]
        )

        return button
    
    def personal_data_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("private images", callback_data='reason-61')],
                [InlineKeyboardButton("Phone number", callback_data='reason-62')],
                [InlineKeyboardButton("Address", callback_data='reason-63')],
                [InlineKeyboardButton("Other personal information", callback_data='reason-64')],
                [InlineKeyboardButton('Back', callback_data='reason-0')]
            ]
        )

        return button
    def Scam_or_spam_button(self):
        button = InlineKeyboardMarkup(
            [
                [InlineKeyboardButton("Phishing", callback_data='reason-81')],
                [InlineKeyboardButton("Impersonation", callback_data='reason-82')],
                [InlineKeyboardButton("Fraudulent sales", callback_data='reason-83')],
                [InlineKeyboardButton("Spam", callback_data='reason-84')],
                [InlineKeyboardButton('Back', callback_data='reason-0')]
            ]
        )

        return button