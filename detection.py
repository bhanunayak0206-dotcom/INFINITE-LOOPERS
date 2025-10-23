# simple_ids.py
import time

# Simulated network traffic

packets = [
    {"source": "192.168.1.2", "destination": "server", "data": "normal request"},
    {"source": "192.168.1.3", "destination": "server", "data": "login attempt"},
    {"source": "192.168.1.3", "destination": "server", "data": "login attempt"},
    {"source": "192.168.1.3", "destination": "server", "data": "attack detected"},
]

# Define suspicious keywords
suspicious_keywords = ["attack", "malware", "exploit"]

# IDS logic
for packet in packets:
    data = packet["data"].lower()
    if any(keyword in data for keyword in suspicious_keywords):
        print(f"[ALERT] Suspicious activity detected from {packet['source']}: {data}")
    else:
        print(f"[INFO] Normal traffic from {packet['source']}")
    time.sleep(1)
