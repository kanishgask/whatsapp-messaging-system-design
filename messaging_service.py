import time
from collections import defaultdict

class MessagingSystem:

    def __init__(self):
        self.users = set()
        self.messages = defaultdict(list)  # chat_id -> list of messages
        self.online_users = set()

    def register_user(self, user_id):
        self.users.add(user_id)

    def go_online(self, user_id):
        self.online_users.add(user_id)

    def go_offline(self, user_id):
        self.online_users.discard(user_id)

    def send_message(self, sender, receiver, content):
        timestamp = time.time()
        chat_id = tuple(sorted([sender, receiver]))

        message = {
            "sender": sender,
            "receiver": receiver,
            "content": content,
            "timestamp": timestamp,
            "status": "sent"
        }

        self.messages[chat_id].append(message)

        if receiver in self.online_users:
            message["status"] = "delivered"

        return message

    def get_chat_history(self, user1, user2):
        chat_id = tuple(sorted([user1, user2]))
        return self.messages[chat_id]


# Demo
if __name__ == "__main__":
    app = MessagingSystem()

    app.register_user(1)
    app.register_user(2)

    app.go_online(2)

    app.send_message(1, 2, "Hello 👋")
    print(app.get_chat_history(1, 2))
