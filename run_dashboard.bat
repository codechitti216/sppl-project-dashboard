@echo off
echo SPPL Project Management Dashboard
echo =====================================
echo.
echo Starting Flask server...
echo Dashboard will be available at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

set FLASK_ENV=offline
python main.py

pause
