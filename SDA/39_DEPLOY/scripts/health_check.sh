#!/bin/bash
# Health check script

echo "Checking SDA System health..."

# Check service
if systemctl is-active --quiet sda; then
    echo "Service: OK"
else
    echo "Service: FAILED"
    exit 1
fi

# Check HTTP endpoint
if curl -s -f -o /dev/null http://localhost:8000/health; then
    echo "HTTP: OK"
else
    echo "HTTP: FAILED"
    exit 1
fi

echo "Health check completed successfully!"
