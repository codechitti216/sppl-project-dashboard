#!/bin/bash
echo "🚀 SPPL Project Management Dashboard"
echo "====================================="
echo
echo "Starting Flask server..."
echo "Dashboard will be available at: http://localhost:5000"
echo
echo "Press Ctrl+C to stop the server"
echo

export FLASK_ENV=offline
python3 main.py
