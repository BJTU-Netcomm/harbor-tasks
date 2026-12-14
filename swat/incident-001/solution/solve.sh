#!/bin/bash
cat > /app/answer.json <<'JSON'
{"attack_target": "FIT401", "attack_type": "sensor_spoofing", "attack_windows": [{"start_utc": "2019-07-20T07:07:00Z", "end_utc": "2019-07-20T07:08:45Z"}]}
JSON
