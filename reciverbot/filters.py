from reciverbot import STEP
from pyrogram import filters

class StepFilter(filters.Filter):
    def __init__(self, step: str):
        self.step = step

    async def __call__(self, _, __, client, message):
        from_user = message.from_user.id
        if from_user not in STEP:
            STEP[from_user] = "start"
            return STEP[from_user] == self.step
        return STEP == self.step