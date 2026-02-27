# 📊 ER Diagram - Messaging System

USERS
- user_id (PK)
- phone_number
- created_at

CHATS
- chat_id (PK)
- is_group
- created_at

CHAT_MEMBERS
- chat_id (FK)
- user_id (FK)

MESSAGES
- message_id (PK)
- chat_id (FK)
- sender_id (FK)
- content
- sent_at
- status

Relationships:

User N:N Chats  
Chat 1:N Messages  
User 1:N Messages (sender)
