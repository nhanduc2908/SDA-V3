#!/bin/bash
# Stop BRS System
echo "Stopping BRS System..."
pkill -f "brs-system-1.0.0.jar"
echo "BRS Service stopped."
