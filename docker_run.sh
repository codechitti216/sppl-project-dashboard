#!/bin/bash
echo "🐳 SPPL Dashboard - Docker Deployment"
echo "====================================="
echo

if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

echo "📦 Building Docker image..."
docker-compose build

echo "🚀 Starting SPPL Dashboard..."
docker-compose up -d

echo "✅ Dashboard started successfully!"
echo "📊 Access at: http://localhost:5000"
echo
echo "To stop: docker-compose down"
echo "To view logs: docker-compose logs -f"
