from pyrogram.types import ReplyKeyboardMarkup


#General buttons
class Buttons:

    #Basic bot start buttons
    def start_button(self):
        start_buttons = ReplyKeyboardMarkup(
            [
                [
                    "Report"
                ],

                [
                    "Add Acount",
                    "Send Message",
                    "Add Admin"
                ],
                [
                    "Report"
                ]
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
    pass