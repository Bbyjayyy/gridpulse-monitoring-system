import random
import time
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

from prometheus_client import start_http_server, Gauge

voltage_metric = Gauge("gridpulse_voltage_volts", "Simulated electrical voltage in volts")
current_metric = Gauge("gridpulse_current_amperes", "Simulated electrical current in amperes")
temperature_metric = Gauge("gridpulse_temperature_celsius", "Simulated equipment temperature in Celsius")

test_mode = {"abnormal": False}

def generate_readings():
    if test_mode["abnormal"]:
        return 250.0, 15.0, 45.0

    return (
        round(random.uniform(210, 240), 2),
        round(random.uniform(5, 20), 2),
        round(random.uniform(25, 65), 2)
    )

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"GridPulse is healthy")
        elif self.path == "/simulate/abnormal":
            test_mode["abnormal"] = True
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Abnormal voltage simulation enabled")
        elif self.path == "/simulate/normal":
            test_mode["abnormal"] = False
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Normal simulation restored")
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return

def start_health_server():
    HTTPServer(("0.0.0.0", 8001), HealthHandler).serve_forever()

print("GRIDPULSE MONITORING")
print("NOTICE: ALL READINGS ARE SIMULATED")

start_http_server(8000)
Thread(target=start_health_server, daemon=True).start()

try:
    while True:
        voltage, current, temperature = generate_readings()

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
    print("GridPulse monitoring stopped.")
