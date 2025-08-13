#!/usr/bin/env python3
"""
SPPL Dashboard - Web Interface Entry Point
Redirects to main application for dashboard access
"""

import sys
import os

def main():
    """Entry point for dashboard access"""
    print("SPPL Project Management Dashboard")
    print("Starting dashboard server...")
    print("Access URL: http://localhost:5000")
    print("")
    print("To start the dashboard, run:")
    print("python main.py")
    print("")
    print("Or run directly from this script...")
    
    # Import and run main application
    try:
        from main import app
        print("Dashboard started successfully!")
        app.run(debug=True, host='0.0.0.0', port=5000)
    except ImportError as e:
        print(f"Error importing main application: {e}")
        print("Please ensure main.py exists and all dependencies are installed.")
    except Exception as e:
        print(f"Error starting dashboard: {e}")

if __name__ == "__main__":
    main()