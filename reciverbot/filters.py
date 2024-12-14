from reciverbot import STEP, OWNER
from pyrogram import filters
from reciverbot.sql_helpers import get_admin_list

class StepFilter(filters.Filter):
    def __init__(self, step: str):
        self.step = step

    async def __call__(self, client, message):
        from_user = message.from_user.id
        if from_user not in STEP:
            STEP[from_user] = "start"
            return STEP[from_user] == self.step
        return STEP[from_user] == self.step
    
class AdminFilter(filters.Filter):
    async def __call__(self, client, message):
        from_user = message.from_user.id
        admins = [OWNER] + get_admin_list()
        return from_user in admins
    
class DataFilter(filters.Filter):

    def __init__(self, data: str):
        self.data = data

    async def __call__(self, client, callback_query):
        return callback_query.data == self.data