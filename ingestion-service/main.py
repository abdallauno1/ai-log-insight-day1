import time, requests, os
from datetime import datetime

API_URL = os.getenv("API_URL", "http://api:8000")

logs = [
    {"timestamp": datetime.utcnow().isoformat(), "level": "INFO", "service": "order-service", "message": "Startup completed"},
    {"timestamp": datetime.utcnow().isoformat(), "level": "ERROR", "service": "payment-service", "message": "Payment gateway timeout"}
]

time.sleep(5)
for log in logs:
    requests.post(f"{API_URL}/logs", json=log)

while True:
    time.sleep(60)
