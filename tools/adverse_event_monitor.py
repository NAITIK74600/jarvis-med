import time
from core.patient_twin import PatientTwin

class AdverseEventMonitor:
    """
    Monitors a PatientTwin for real-time adverse event risk and triggers alerts.
    """
    def __init__(self, twin: PatientTwin, alert_callback=None):
        self.twin = twin
        self.alert_callback = alert_callback or self.default_alert
        self.active = False

    def start_monitoring(self, interval=1.0):
        self.active = True
        print("[Monitor] Real-time adverse event monitoring started.")
        while self.active:
            event = self.check_for_adverse_event()
            if event:
                self.alert_callback(event)
            time.sleep(interval)

    def stop_monitoring(self):
        self.active = False
        print("[Monitor] Monitoring stopped.")

    def check_for_adverse_event(self):
        # Example: Detects dangerous heart rate or temperature
        if not self.twin.real_time_stream:
            return None
        last = self.twin.real_time_stream[-1]
        if last["type"] == "HeartRate" and last["value"] > 130:
            return f"ALERT: Tachycardia detected (HR={last['value']})! Possible arrhythmia."
        if last["type"] == "Temperature" and last["value"] > 104:
            return f"ALERT: Hyperpyrexia detected (Temp={last['value']}F)! Possible sepsis or heat stroke."
        # Add more rules as needed
        return None

    def default_alert(self, message):
        print(f"[ALERT] {message}")
