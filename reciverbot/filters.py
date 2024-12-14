from reciverbot import STEP
from pyrogram import filters


class StepFilter(filters.Filter):
    def __init__(self, step:str):
        self.step = step


    def __call__(self, client, message):
        from_user = message.from_user.id
        
        if from_user not in STEP:
            STEP[from_user] = "Home"
            
        print(STEP)
        return STEP[from_user] == self.step
        
        
    