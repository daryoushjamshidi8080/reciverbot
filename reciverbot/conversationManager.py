

class ConversationManager:

    def __init__(self):
        #dic save stauts user 
        self.user_states = {}
        
    #save status user 
    def set_user_state(self, chat_id, state):
        self.user_states[chat_id] = state
    
    # get status user
    def get_user_state(self, chat_id):
        return self.user_states.get(chat_id)
    
    #remove status user 
    def clear_user_state(self, chat_id):
        if chat_id in self.user_states:
            del self.user_states[chat_id]

