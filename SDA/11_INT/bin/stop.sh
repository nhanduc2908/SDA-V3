#!/bin/bash
# Stop INT Integration System
echo "Stopping INT Integration System..."
pkill -f "int-system-1.0.0.jar"
echo "INT Service stopped."
