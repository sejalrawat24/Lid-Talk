# sensor/lid_sensor.py
import time
from pybooklid import read_lid_angle

class LidSensor:
    def __init__(self):
        print("[LidSensor] Initialized")

    def get_lid_angle(self):
        """Read the current lid angle"""
        try:
            angle = read_lid_angle()  # Correct function
            if angle is not None:
                print(f"[LidSensor] Current Angle: {angle:.1f}°")
            return angle
        except Exception as e:
            print(f"[Error] Could not read lid angle: {e}")
            return None

    def start_reading(self):
        """Continuously yield lid angles"""
        while True:
            angle = self.get_lid_angle()
            if angle is not None:
                yield angle
            time.sleep(1)
