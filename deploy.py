#!/usr/bin/env python3
"""
SPPL Dashboard Deployment Script
Handles setup, installation, and deployment of the dashboard
"""

import os
import sys
import subprocess
import shutil
import requests
from pathlib import Path

class DashboardDeployer:
    def __init__(self):
        self.base_dir = Path(__file__).parent
        self.static_dir = self.base_dir / 'static'
        self.offline_assets = {
            'bootstrap.min.css': 'https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css',
            'bootstrap.bundle.min.js': 'https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js',
            'fontawesome.min.css': 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css',
            'chart.min.js': 'https://cdn.jsdelivr.net/npm/chart.js/dist/chart.umd.js'
        }
    
    def check_python(self):
        """Check Python version"""
        print("🐍 Checking Python version...")
        version = sys.version_info
        if version.major < 3 or (version.major == 3 and version.minor < 7):
            print("❌ Python 3.7+ is required")
            sys.exit(1)
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    
    def install_requirements(self):
        """Install Python requirements"""
        print("📦 Installing Python requirements...")
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], 
                         check=True, cwd=self.base_dir)
            print("✅ Requirements installed successfully")
        except subprocess.CalledProcessError:
            print("❌ Failed to install requirements")
            sys.exit(1)
    
    def download_offline_assets(self):
        """Download external assets for offline use"""
        print("📥 Downloading offline assets...")
        
        # Create static directory if it doesn't exist
        self.static_dir.mkdir(exist_ok=True)
        
        for filename, url in self.offline_assets.items():
            file_path = self.static_dir / filename
            
            if file_path.exists():
                print(f"⏭️  {filename} already exists, skipping...")
                continue
            
            try:
                print(f"📥 Downloading {filename}...")
                response = requests.get(url, timeout=30)
                response.raise_for_status()
                
                with open(file_path, 'wb') as f:
                    f.write(response.content)
                
                print(f"✅ Downloaded {filename}")
            except Exception as e:
                print(f"❌ Failed to download {filename}: {e}")
                print("⚠️  Dashboard will work with internet connection only")
    
    def create_run_scripts(self):
        """Create platform-specific run scripts"""
        print("📝 Creating run scripts...")
        
        # Windows batch script
        windows_script = """@echo off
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
"""
        
        # Linux/Mac shell script
        unix_script = """#!/bin/bash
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
"""
        
        # Write scripts with proper encoding
        with open(self.base_dir / 'run_dashboard.bat', 'w', encoding='utf-8') as f:
            f.write(windows_script)
        
        with open(self.base_dir / 'run_dashboard.sh', 'w', encoding='utf-8') as f:
            f.write(unix_script)
        
        # Make shell script executable on Unix systems
        if os.name == 'posix':
            os.chmod(self.base_dir / 'run_dashboard.sh', 0o755)
        
        print("✅ Run scripts created")
        print("   Windows: run_dashboard.bat")
        print("   Linux/Mac: run_dashboard.sh")
    
    def create_desktop_shortcut(self):
        """Create desktop shortcut (Windows only)"""
        if os.name != 'nt':
            return
        
        print("🖥️  Creating desktop shortcut...")
        try:
            import winshell
            from win32com.client import Dispatch
            
            desktop = winshell.desktop()
            shortcut_path = os.path.join(desktop, "SPPL Dashboard.lnk")
            target = str(self.base_dir / "run_dashboard.bat")
            
            shell = Dispatch('WScript.Shell')
            shortcut = shell.CreateShortCut(shortcut_path)
            shortcut.Targetpath = target
            shortcut.WorkingDirectory = str(self.base_dir)
            shortcut.IconLocation = target
            shortcut.save()
            
            print("✅ Desktop shortcut created")
        except ImportError:
            print("⚠️  Could not create desktop shortcut (winshell not available)")
        except Exception as e:
            print(f"⚠️  Could not create desktop shortcut: {e}")
    
    def create_docker_setup(self):
        """Create Docker setup files"""
        print("🐳 Creating Docker setup...")
        
        dockerfile = """FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Set environment variables
ENV FLASK_ENV=production
ENV PYTHONPATH=/app

# Expose port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:5000/api/kpis || exit 1

# Run application
CMD ["python", "main.py"]
"""
        
        docker_compose = """version: '3.8'

services:
  sppl-dashboard:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
    volumes:
      - ./bd_daily_report.csv:/app/bd_daily_report.csv:ro
      - ./individual_budget.csv:/app/individual_budget.csv:ro
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/api/kpis"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
"""
        
        # Write Docker files
        with open(self.base_dir / 'Dockerfile', 'w', encoding='utf-8') as f:
            f.write(dockerfile)
        
        with open(self.base_dir / 'docker-compose.yml', 'w', encoding='utf-8') as f:
            f.write(docker_compose)
        
        # Create Docker run script
        docker_script = """#!/bin/bash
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
"""
        
        with open(self.base_dir / 'docker_run.sh', 'w', encoding='utf-8') as f:
            f.write(docker_script)
        
        if os.name == 'posix':
            os.chmod(self.base_dir / 'docker_run.sh', 0o755)
        
        print("✅ Docker setup created")
        print("   Files: Dockerfile, docker-compose.yml, docker_run.sh")
    
    def validate_setup(self):
        """Validate the deployment setup"""
        print("🔍 Validating setup...")
        
        # Check required files
        required_files = [
            'main.py', 'dashboard.py', 'requirements.txt',
            'bd_daily_report.csv', 'templates/index.html',
            'static/style.css', 'static/script.js'
        ]
        
        missing_files = []
        for file_path in required_files:
            if not (self.base_dir / file_path).exists():
                missing_files.append(file_path)
        
        if missing_files:
            print("❌ Missing required files:")
            for file in missing_files:
                print(f"   - {file}")
            return False
        
        print("✅ All required files present")
        return True
    
    def deploy(self, mode='offline'):
        """Main deployment function"""
        print("🚀 SPPL Dashboard Deployment")
        print("=" * 40)
        print()
        
        # Validation
        if not self.validate_setup():
            sys.exit(1)
        
        # Setup steps
        self.check_python()
        self.install_requirements()
        
        if mode == 'offline':
            self.download_offline_assets()
        
        self.create_run_scripts()
        self.create_desktop_shortcut()
        self.create_docker_setup()
        
        print()
        print("🎉 Deployment completed successfully!")
        print("=" * 40)
        print()
        print("📋 Quick Start:")
        print("   1. Double-click 'run_dashboard.bat' (Windows)")
        print("   2. Or run './run_dashboard.sh' (Linux/Mac)")
        print("   3. Open http://localhost:5000 in your browser")
        print()
        print("🐳 Docker Deployment:")
        print("   1. Run './docker_run.sh'")
        print("   2. Access at http://localhost:5000")
        print()
        print("📊 Dashboard Features:")
        print("   - Real-time project tracking")
        print("   - Budget analysis and reporting")
        print("   - Team workload distribution")
        print("   - Automated alerts and notifications")
        print("   - Weekly and monthly reports")

def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='SPPL Dashboard Deployment Tool')
    parser.add_argument('--mode', choices=['offline', 'online'], default='offline',
                       help='Deployment mode (default: offline)')
    parser.add_argument('--no-docker', action='store_true',
                       help='Skip Docker setup creation')
    
    args = parser.parse_args()
    
    deployer = DashboardDeployer()
    deployer.deploy(mode=args.mode)

if __name__ == '__main__':
    main()
