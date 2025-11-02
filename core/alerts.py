from config.settings import HEART_RATE_MAX, TEMP_MAX

def check_and_alert(vitals):
    hr = vitals["heart_rate"]
    temp = vitals["temperature"]
    
    if hr > HEART_RATE_MAX or temp > TEMP_MAX:
        print(f"ALERT: HR={hr}, Temp={temp}")
    else:
        print("Vitals normal.")

__all__ = ['check_and_alert']