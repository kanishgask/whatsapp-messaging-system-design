# 🏗️ Real-Time Messaging Architecture

Mobile Client
   ↓ (WebSocket)
Gateway Servers
   ↓
Messaging Service Cluster
   ↓
Message Queue (Kafka)
   ↓
Storage Layer (Sharded DB)
   ↓
Push Notification Service (FCM/APNS)

---

# Component Explanation

## WebSocket Gateway
- Maintains persistent connections
- Routes messages instantly

## Messaging Service
- Validates users
- Stores messages
- Publishes events to queue

## Message Queue
- Ensures reliability
- Handles retry logic
- Smooths traffic spikes

## Storage Layer
- Sharded by chat_id
- High write optimization

## Push Notifications
- Alerts offline users

---

# Scaling Strategy

- Horizontal server scaling
- DB sharding
- Queue partitioning
- Read replicas

---

# Failure Handling

If one node crashes:
- Gateway reconnects
- Queue ensures no message loss
- Replication prevents data loss
