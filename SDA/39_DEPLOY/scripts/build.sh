#!/bin/bash
# Build script

echo "Building SDA System..."
echo "Version: "

# Build steps
echo "Building backend..."
cd backend
python setup.py build

echo "Building frontend..."
cd ../frontend
npm run build

echo "Build completed successfully!"
