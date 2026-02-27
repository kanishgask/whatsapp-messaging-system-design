# 💬 WhatsApp Messaging System Design

> Day 5 – Elite Backend Engineering Series 🚀

---

## 📌 Problem Statement

Design a real-time messaging system like WhatsApp.

System should:
- Send 1:1 messages
- Support group messaging
- Show message status (sent, delivered, read)
- Deliver messages instantly
- Handle millions of users

---

# 🎯 Functional Requirements

- User registration
- Send & receive messages
- Create groups
- Message acknowledgments
- Offline message support

---

# ⚙️ Non-Functional Requirements

- Low latency (<100ms message delivery)
- High availability
- Scalability to millions of users
- Fault tolerance
- Data durability

---

# 👥 Capacity Planning (Assumption)

- 200M users
- 50M daily active users
- Avg 100 messages per user per day

= 5 Billion messages/day

Write-heavy system 🔥

---

# 🧠 High-Level Architecture

Client (Mobile App)
      ↓
WebSocket Gateway
      ↓
Messaging Service
      ↓
Message Queue
      ↓
Database (Sharded)
      ↓
Push Notification Service

---

# 🚀 Key Concepts Demonstrated

- Real-time communication
- WebSockets
- Message queues
- Event-driven architecture
- Horizontal scaling
- Database sharding

---

# 🏆 Design Strategy

✔ Store messages permanently  
✔ Push instantly if user online  
✔ Queue if user offline  
✔ Deliver once user reconnects  

---

# 🔐 Security Considerations

- End-to-end encryption
- Message authentication
- Spam detection
- Rate limiting

---

⭐ Designed for High Package Backend Roles
