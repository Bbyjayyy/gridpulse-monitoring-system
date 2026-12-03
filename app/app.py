
import random
import time
from datetime import datetime

def generate_readings():
    voltage = round(random.uniform(210, 240), 2)
    current = round(random.uniform(5, 20), 2)
    temperature = round(random.uniform(25, 65), 2)

    return voltage, current, temperature


print("===================================")
print("       GRIDPULSE MONITORING")
print("===================================")
print("NOTICE: ALL READINGS ARE SIMULATED")
print()

try:
    while True:
        voltage, current, temperature = generate_readings()

        print(f"Timestamp: {datetime.now()}")
        print(f"Voltage: {voltage} V")
        print(f"Current: {current} A")
        print(f"Temperature: {temperature} °C")
        print("-----------------------------------")

        time.sleep(3)

except KeyboardInterrupt:
    print("\nGridPulse monitoring stopped.")
