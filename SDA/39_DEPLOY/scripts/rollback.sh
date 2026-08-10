#!/bin/bash
# Rollback script

ENVIRONMENT=
VERSION=

echo "Rolling back SDA System to  on "

# Rollback steps
echo "Stopping services..."
systemctl stop sda

echo "Restoring previous version..."
cp -r backups//* /var/www/sda/

echo "Starting services..."
systemctl start sda

echo "Rollback completed!"
