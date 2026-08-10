#!/bin/bash
# Start NTS System
echo "========================================"
echo " NTS Network Time Service"
echo " Module: 36_NTS"
echo "========================================"
echo ""
echo "Starting NTS Service..."

JAVA_OPTS="-Xms512m -Xmx1024m -Dspring.profiles.active=production"

java $JAVA_OPTS -jar target/nts-system-1.0.0.jar
