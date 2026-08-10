#!/bin/bash
# Start ADMIN System
echo "========================================"
echo " ADMIN Administration System"
echo " Module: 38_ADMIN"
echo "========================================"
echo ""
echo "Starting ADMIN Service..."

JAVA_OPTS="-Xms512m -Xmx1024m -Dspring.profiles.active=production"

java $JAVA_OPTS -jar target/admin-system-1.0.0.jar
