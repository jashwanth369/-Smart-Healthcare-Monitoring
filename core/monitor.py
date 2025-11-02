import time
from .sensors import get_vitals
from .alerts import check_and_alert
from utils.logger import log_vitals

class HealthMonitor:
    def start(self):
        print("Smart Healthcare Monitoring Started...")
        while True:
            vitals = get_vitals()
            check_and_alert(vitals)
            log_vitals(vitals)
            time.sleep(5)

__all__ = ['HealthMonitor']