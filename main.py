from sensor.lid_sensor import LidSensor
from behavior.lid_behavior import LidBehavior

def main():
    sensor = LidSensor()
    behavior = LidBehavior()

    try:
        for angle in sensor.start_reading():
            behavior.react_to_angle(angle)
    except KeyboardInterrupt:
        print("\n[System] Exiting LidTalk. Goodbye!")

if __name__ == "__main__":
    main()
