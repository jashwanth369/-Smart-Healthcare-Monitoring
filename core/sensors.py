import random
import datetime

def get_vitals():
    return {
        "timestamp": datetime.datetime.now(),
        "heart_rate": random.randint(60, 100),
        "temperature": round(random.uniform(36.5, 37.5), 1)
    }

__all__ = ['get_vitals']