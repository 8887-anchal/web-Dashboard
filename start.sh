#!/bin/bash

# Quick Start Script for Data Visualization Dashboard
# Works on macOS and Linux

echo ""
echo "========================================"
echo "  Data Visualization Dashboard"
echo "  Quick Start Script (Docker)"
echo "========================================"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "ERROR: Docker is not installed"
    echo "Please install Docker from: https://www.docker.com/products/docker-desktop"
    exit 1
fi

echo "[1/3] Checking Docker..."
echo "✓ Docker found:"
docker --version
echo ""

echo "[2/3] Building and starting services..."
echo "Starting MongoDB, FastAPI Backend, and React Frontend..."
echo "This may take 2-3 minutes on first run..."
echo ""

docker-compose up --build

echo ""
echo "========================================"
echo "  Dashboard Started!"
echo "========================================"
echo ""
echo "🌐 Frontend:  http://localhost:5173"
echo "📡 Backend:   http://localhost:8000"
echo "📚 API Docs:  http://localhost:8000/docs"
echo "🗄️  MongoDB:   localhost:27017"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""
