from reciverbot import STEP, OWNER
from pyrogram import filters
from reciverbot.sql_helpers import get_admin_list

class StepFilter(filters.Filter):
    def __init__(self, step: str):
        self.step = step

    async def __call__(self, client, message):
        from_user = message.from_user.id
        if from_user not in STEP:
            STEP[from_user] = "Home"
            return STEP[from_user] == self.step
        if type(STEP[from_user]) == tuple:
            return STEP[from_user][0] == self.step
        return STEP[from_user] == self.step
    
class AdminFilter(filters.Filter):

    def __init__(self, access_level: int = 1):
        """
        1 - Admin
        2 - Super Admin
        """
        self.access_level = access_level
    async def __call__(self, client, message):
        from_user = message.from_user.id
        admins = [OWNER] + get_admin_list(
            access_level=self.access_level
        )
        return from_user in admins
    
class DataFilter(filters.Filter):

    def __init__(self, data: str):
        self.data = data

    async def __call__(self, client, callback_query):
        return callback_query.data == self.data


class OwnerFilter(filters.Filter):
    async def __call__(self, client, message):
        from_user = message.from_user.id if message.from_user else None
        return OWNER == from_user
