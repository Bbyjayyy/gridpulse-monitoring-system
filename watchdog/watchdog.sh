#!/bin/bash
APP="gridpulse-app"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG="$SCRIPT_DIR/recovery.log"
FAILURES=0
ATTEMPTS=0
MAX_ATTEMPTS=3
COOLDOWN=30

echo "GridPulse watchdog started: $(date)" | tee -a "$LOG"

while true; do
    if curl -fsS --max-time 3 http://localhost:8001/health >/dev/null; then
        FAILURES=0
    else
        ((FAILURES++))
        echo "$(date): Health check failed ($FAILURES/3)" | tee -a "$LOG"

        if [ "$FAILURES" -ge 3 ]; then
            if [ "$ATTEMPTS" -lt "$MAX_ATTEMPTS" ]; then
                echo "$(date): Attempting recovery $((ATTEMPTS+1))/$MAX_ATTEMPTS" | tee -a "$LOG"
                docker start "$APP" >> "$LOG" 2>&1
                ((ATTEMPTS++))
                FAILURES=0
                sleep "$COOLDOWN"
            else
                echo "$(date): Maximum recovery attempts reached. Manual intervention required." | tee -a "$LOG"
                break
            fi
        fi
    fi
    sleep 5
done
