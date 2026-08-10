#!/bin/bash
# Deploy script

ENVIRONMENT=
VERSION=

echo "Deploying SDA System to "
echo "Version: "

# Deploy steps
echo "Stopping services..."
systemctl stop sda

echo "Deploying files..."
cp -r dist/* /var/www/sda/

echo "Starting services..."
systemctl start sda

echo "Deployment completed!"
