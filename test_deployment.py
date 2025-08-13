#!/usr/bin/env python3
"""
SPPL Dashboard Deployment Test Script
Tests the deployment setup and verifies all components work correctly
"""

import os
import sys
import time
import requests
import subprocess
from pathlib import Path
import json

class DeploymentTester:
    def __init__(self):
        self.base_dir = Path(__file__).parent
        self.test_results = []
        self.server_process = None
    
    def log_test(self, test_name, passed, message=""):
        """Log test result"""
        status = "✅ PASS" if passed else "❌ FAIL"
        self.test_results.append({
            'test': test_name,
            'passed': passed,
            'message': message
        })
        print(f"{status} {test_name}")
        if message:
            print(f"    {message}")
    
    def test_python_version(self):
        """Test Python version compatibility"""
        version = sys.version_info
        if version.major >= 3 and version.minor >= 7:
            self.log_test("Python Version", True, f"Python {version.major}.{version.minor}.{version.micro}")
            return True
        else:
            self.log_test("Python Version", False, f"Python {version.major}.{version.minor}.{version.micro} - Requires 3.7+")
            return False
    
    def test_required_files(self):
        """Test if all required files exist"""
        required_files = [
            'main.py', 'dashboard.py', 'config.py', 'deploy.py',
            'requirements.txt', 'bd_daily_report.csv',
            'templates/index.html', 'templates/index_offline.html',
            'static/style.css', 'static/script.js',
            'Dockerfile', 'docker-compose.yml',
            'run_dashboard.bat', 'run_dashboard.sh'
        ]
        
        missing_files = []
        for file_path in required_files:
            if not (self.base_dir / file_path).exists():
                missing_files.append(file_path)
        
        if not missing_files:
            self.log_test("Required Files", True, f"All {len(required_files)} files present")
            return True
        else:
            self.log_test("Required Files", False, f"Missing: {', '.join(missing_files)}")
            return False
    
    def test_dependencies(self):
        """Test if Python dependencies can be imported"""
        try:
            import flask
            import pandas
            import flask_cors
            self.log_test("Python Dependencies", True, "All dependencies can be imported")
            return True
        except ImportError as e:
            self.log_test("Python Dependencies", False, f"Import error: {e}")
            return False
    
    def test_csv_data(self):
        """Test if CSV data files are readable"""
        try:
            import pandas as pd
            
            # Test main data file
            df = pd.read_csv(self.base_dir / 'bd_daily_report.csv')
            if df.empty:
                self.log_test("CSV Data", False, "bd_daily_report.csv is empty")
                return False
            
            self.log_test("CSV Data", True, f"Data files readable, {len(df)} rows in main CSV")
            return True
        except Exception as e:
            self.log_test("CSV Data", False, f"Error reading CSV: {e}")
            return False
    
    def test_configuration(self):
        """Test configuration loading"""
        try:
            sys.path.insert(0, str(self.base_dir))
            from config import get_config
            
            config_class = get_config()
            self.log_test("Configuration", True, f"Config loaded: {config_class.__name__}")
            return True
        except Exception as e:
            self.log_test("Configuration", False, f"Config error: {e}")
            return False
    
    def start_test_server(self):
        """Start the Flask server for testing"""
        try:
            # Set environment
            env = os.environ.copy()
            env['FLASK_ENV'] = 'offline'
            env['PYTHONPATH'] = str(self.base_dir)
            
            # Start server process
            self.server_process = subprocess.Popen(
                [sys.executable, 'main.py'],
                cwd=self.base_dir,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            # Wait for server to start
            time.sleep(3)
            
            if self.server_process.poll() is None:
                self.log_test("Server Start", True, "Flask server started")
                return True
            else:
                stdout, stderr = self.server_process.communicate()
                self.log_test("Server Start", False, f"Server failed: {stderr.decode()}")
                return False
        except Exception as e:
            self.log_test("Server Start", False, f"Error starting server: {e}")
            return False
    
    def test_api_endpoints(self):
        """Test API endpoints"""
        if not self.server_process or self.server_process.poll() is not None:
            self.log_test("API Endpoints", False, "Server not running")
            return False
        
        base_url = "http://localhost:5000"
        endpoints = [
            "/api/kpis",
            "/api/charts/status", 
            "/api/charts/team",
            "/api/charts/budget",
            "/api/projects",
            "/api/budget"
        ]
        
        passed_endpoints = 0
        for endpoint in endpoints:
            try:
                response = requests.get(f"{base_url}{endpoint}", timeout=5)
                if response.status_code == 200:
                    passed_endpoints += 1
                else:
                    print(f"    ⚠️  {endpoint}: HTTP {response.status_code}")
            except requests.exceptions.RequestException as e:
                print(f"    ❌ {endpoint}: {e}")
        
        if passed_endpoints == len(endpoints):
            self.log_test("API Endpoints", True, f"All {len(endpoints)} endpoints working")
            return True
        else:
            self.log_test("API Endpoints", False, f"{passed_endpoints}/{len(endpoints)} endpoints working")
            return False
    
    def test_web_interface(self):
        """Test web interface"""
        if not self.server_process or self.server_process.poll() is not None:
            self.log_test("Web Interface", False, "Server not running")
            return False
        
        try:
            response = requests.get("http://localhost:5000", timeout=5)
            if response.status_code == 200 and "SPPL" in response.text:
                self.log_test("Web Interface", True, "Dashboard loads correctly")
                return True
            else:
                self.log_test("Web Interface", False, f"HTTP {response.status_code}")
                return False
        except requests.exceptions.RequestException as e:
            self.log_test("Web Interface", False, f"Request error: {e}")
            return False
    
    def stop_test_server(self):
        """Stop the test server"""
        if self.server_process:
            self.server_process.terminate()
            try:
                self.server_process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.server_process.kill()
                self.server_process.wait()
            print("🛑 Test server stopped")
    
    def test_docker_setup(self):
        """Test Docker configuration"""
        try:
            # Check if Docker files exist and are valid
            dockerfile = self.base_dir / 'Dockerfile'
            compose_file = self.base_dir / 'docker-compose.yml'
            
            if not dockerfile.exists() or not compose_file.exists():
                self.log_test("Docker Setup", False, "Docker files missing")
                return False
            
            # Basic validation of Docker files
            dockerfile_content = dockerfile.read_text()
            if "FROM python:" not in dockerfile_content:
                self.log_test("Docker Setup", False, "Invalid Dockerfile")
                return False
            
            self.log_test("Docker Setup", True, "Docker files present and valid")
            return True
        except Exception as e:
            self.log_test("Docker Setup", False, f"Error checking Docker setup: {e}")
            return False
    
    def run_all_tests(self):
        """Run all deployment tests"""
        print("🧪 SPPL Dashboard Deployment Test Suite")
        print("=" * 50)
        print()
        
        # Pre-server tests
        tests_passed = 0
        total_tests = 0
        
        basic_tests = [
            self.test_python_version,
            self.test_required_files,
            self.test_dependencies,
            self.test_csv_data,
            self.test_configuration,
            self.test_docker_setup
        ]
        
        print("📋 Basic Tests:")
        for test in basic_tests:
            total_tests += 1
            if test():
                tests_passed += 1
        
        print()
        
        # Server tests
        if tests_passed >= 5:  # Only run server tests if basics pass
            print("🌐 Server Tests:")
            server_tests = [
                self.start_test_server,
                self.test_web_interface,
                self.test_api_endpoints
            ]
            
            for test in server_tests:
                total_tests += 1
                if test():
                    tests_passed += 1
            
            self.stop_test_server()
        else:
            print("⏭️  Skipping server tests due to basic test failures")
        
        print()
        print("📊 Test Results Summary")
        print("=" * 30)
        
        for result in self.test_results:
            status = "✅" if result['passed'] else "❌"
            print(f"{status} {result['test']}")
        
        print()
        print(f"Overall: {tests_passed}/{total_tests} tests passed")
        
        if tests_passed == total_tests:
            print("🎉 All tests passed! Deployment is ready.")
            print()
            print("🚀 Quick Start:")
            print("  Windows: Double-click 'run_dashboard.bat'")
            print("  Linux/Mac: Run './run_dashboard.sh'")
            print("  Docker: Run './docker_run.sh'")
            return True
        else:
            print("⚠️  Some tests failed. Please check the issues above.")
            return False

def main():
    """Main test runner"""
    tester = DeploymentTester()
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
