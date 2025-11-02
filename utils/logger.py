import csv
from datetime import datetime
import os

def log_vitals(vitals):
    filename = os.path.join("data", "logs", f"vitals_{datetime.now().strftime('%Y-%m-%d')}.csv")
    file_exists = os.path.isfile(filename)
    
    with open(filename, 'a', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "heart_rate", "temperature"])
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "timestamp": vitals["timestamp"],
            "heart_rate": vitals["heart_rate"],
            "temperature": vitals["temperature"]
        })

__all__ = ['log_vitals']