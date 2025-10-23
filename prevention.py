# simple_ips.py
import time

packets = [
    {"source": "192.168.1.2", "destination": "server", "data": "normal request"},
    {"source": "192.168.1.3", "destination": "server", "data": "attack attempt"},
    {"source": "192.168.1.3", "destination": "server", "data": "attack again"},
    {"source": "192.168.1.4", "destination": "server", "data": "login request"},
]

suspicious_keywords = ["attack", "malware", "exploit"]
blocked_ips = set()

for packet in packets:
    src = packet["source"]
    data = packet["data"].lower()

    # Skip blocked IPs
    if src in blocked_ips:
        print(f"[BLOCKED] Dropped packet from {src}")
        continue

    # Detection
    if any(keyword in data for keyword in suspicious_keywords):
        print(f"[ALERT] Intrusion detected from {src}! Blocking...")
        blocked_ips.add(src)
    else:
        print(f"[INFO] Normal traffic from {src}")
    time.sleep(1)
