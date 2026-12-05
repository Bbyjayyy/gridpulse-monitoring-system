# GridPulse: Containerised Monitoring and Automated Incident Response System

## 1. Project Overview

GridPulse is a containerised electrical monitoring and automated incident response system built to demonstrate how DevOps tools can be used to monitor simulated electrical parameters, detect abnormal conditions, and recover from application failures.

The application generates simulated voltage, current, and equipment temperature readings. Prometheus collects the metrics, Grafana displays them, and a watchdog script monitors application health and performs automated recovery when the application fails.

**Important:** All electrical readings are simulated. This project does not use physical sensors or control real electrical equipment.

## 2. Technologies Used

- Python 3.12 – Monitoring application and simulated readings
- Docker – Application containerisation
- Docker Compose – Multi-container orchestration
- Prometheus – Metrics collection and alerting
- Grafana – Monitoring dashboard and visualisation
- Bash – Automated recovery watchdog
- Git and GitHub – Version control and project hosting

## 3. System Architecture

```mermaid
flowchart TD
    A[Simulated Electrical Readings] --> B[Python GridPulse Application]
    B --> C[Prometheus Metrics Endpoint]
    C --> D[Prometheus Monitoring]
    D --> E[Grafana Dashboard]
    D --> F[Alert Rules]
    B --> G[Health Endpoint]
    G --> H[Bash Recovery Watchdog]
    H --> I[Docker Container Restart]
    I --> B
```

## 4. Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application homepage |
| `/health` | Application health check |
| `/metrics` | Prometheus metrics |
| `/simulate/abnormal` | Enables abnormal simulated readings |
| `/simulate/normal` | Restores normal simulated readings |

The application exposes metrics for:

- Voltage (V)
- Current (A)
- Equipment temperature (°C)

## 5. Monitoring and Alerting

Prometheus collects metrics every five seconds and evaluates the configured alert rules.

The project uses the following illustrative simulation thresholds:

| Parameter | Expected Range | Alert Condition |
|---|---|---|
| Voltage | 210–240 V | Below 210 V or above 240 V |
| Current | 5–20 A | Below 5 A or above 20 A |
| Temperature | Up to 60°C | Above 60°C |
| Application availability | UP | Prometheus cannot scrape the application |

These thresholds are project demonstration values, not universal electrical safety standards.

Alerts remain pending for 10 seconds before firing when their conditions persist.

## 6. Automated Incident Response

A Bash watchdog monitors the application's `/health` endpoint.

The recovery process works as follows:

1. The watchdog performs regular health checks.
2. It counts consecutive failed checks.
3. After three consecutive failures, it initiates recovery.
4. Docker starts the affected application container.
5. The watchdog records recovery activity in a log file.
6. A 30-second cooldown prevents immediate repeated recovery attempts.
7. Recovery is limited to three attempts before manual intervention is required.

**Important distinction:** Abnormal electrical readings trigger monitoring alerts only. They do not automatically restart the application.

## 7. Demonstration Scenarios

### Scenario 1: Abnormal Electrical Readings

The abnormal simulation endpoint was activated to produce a voltage reading outside the configured expected range.

Prometheus detected the abnormal voltage and triggered the `AbnormalVoltage` alert.

The application remained running, demonstrating that abnormal readings are handled through alerting rather than application restarts.

### Scenario 2: Application Failure and Recovery

The GridPulse application container was deliberately stopped to simulate an application failure.

The watchdog detected three consecutive failed health checks and initiated recovery.

Docker successfully started the application container again. The health endpoint subsequently confirmed that the application was healthy.

Recovery activity was recorded in `watchdog/recovery.log`.

## 8. Running the Project

Build and start the services:

```bash
docker compose up -d --build
## 8. Running the Project

Build and start all services:

```bash
docker compose up -d --build
```

Check the status of all containers:

```bash
docker compose ps
```

Access the services using the following URLs:

- **Application health endpoint:** http://localhost:8001/health
- **Prometheus:** http://localhost:9091
- **Grafana:** http://localhost:3001

To start the automated recovery watchdog, open an Ubuntu terminal in the project directory and run:

```bash
bash watchdog/watchdog.sh
```

To stop the watchdog, press `Ctrl + C` in the terminal where it is running.

To stop the Docker Compose services:

```bash
docker compose down
```

## 9. Project Evidence

The evidence directory contains records demonstrating the monitoring and automated recovery capabilities of GridPulse.

Evidence includes:

- Grafana electrical monitoring dashboard
- Docker Compose containers running
- Prometheus targets showing application availability
- Abnormal voltage alert firing
- Application remaining operational during abnormal readings
- Watchdog detecting application failure
- Successful application recovery
- Health endpoint confirming service restoration
- Automated recovery log

## 10. Limitations and Future Improvements

- Electrical readings are simulated and do not come from physical electrical sensors.
- The watchdog currently runs as a Bash process on the Docker host.
- The project does not control real electrical equipment.
- Future improvements could include persistent monitoring data, email notifications, more detailed recovery reporting, and deployment to an AWS EC2 instance.

## 11. Conclusion

GridPulse demonstrates how containerisation, monitoring, alerting, and automated incident response can work together in a practical DevOps environment.

The project demonstrates the ability to monitor simulated electrical parameters, detect abnormal readings, identify application failures, and automatically restore application availability.

It also highlights the importance of distinguishing between abnormal monitored conditions and actual application failures, ensuring that automated recovery is only triggered when the application itself becomes unavailable.
