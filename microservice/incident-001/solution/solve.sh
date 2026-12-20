#!/bin/bash
cat > /app/answer.json <<'JSON'
{"affected_service": "adservice", "root_cause": "cpu_overload"}
JSON
