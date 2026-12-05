
import random
import time
from datetime import datetime

from prometheus_client import start_http_server, Gauge

# Create metrics that Prometheus can collect
voltage_metric = Gauge("gridpulse_voltage_volts", "Simulated electrical voltage in volts")
current_metric = Gauge("gridpulse_current_amperes", "Simulated electrical current in amperes")
temperature_metric = Gauge("gridpulse_temperature_celsius", "Simulated equipment temperature in Celsius")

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

# Start the Prometheus metrics server on port 8000
start_http_server(8000)
print("Prometheus metrics available at http://localhost:8000/metrics")
print()

try:
    while True:
        voltage, current, temperature = generate_readings()

        # Update Prometheus metrics
        voltage_metric.set(voltage)
        current_metric.set(current)
        temperature_metric.set(temperature)

        print(f"Timestamp: {datetime.now()}")
        print(f"Voltage: {voltage} V")
        print(f"Current: {current} A")
        print(f"Temperature: {temperature} °C")
        print("-----------------------------------")

        time.sleep(3)

except KeyboardInterrupt:
    print("\nGridPulse monitoring stopped.")
