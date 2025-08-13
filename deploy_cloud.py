#!/usr/bin/env python3
"""
SPPL Dashboard Cloud Deployment Script
Deploy to various cloud platforms for public access
"""

import os
import sys
import subprocess
import json
from pathlib import Path

class CloudDeployer:
    def __init__(self):
        self.base_dir = Path(__file__).parent
        
    def deploy_to_heroku(self):
        """Deploy to Heroku (Free tier available)"""
        print("🚀 Deploying to Heroku...")
        
        # Create Procfile
        procfile_content = "web: gunicorn --bind 0.0.0.0:$PORT main:app"
        with open(self.base_dir / 'Procfile', 'w') as f:
            f.write(procfile_content)
        
        # Create runtime.txt
        runtime_content = "python-3.9.18"
        with open(self.base_dir / 'runtime.txt', 'w') as f:
            f.write(runtime_content)
        
        print("📋 Files created for Heroku deployment:")
        print("  - Procfile")
        print("  - runtime.txt")
        print()
        print("🔧 Manual steps to complete Heroku deployment:")
        print("1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli")
        print("2. Login to Heroku: heroku login")
        print("3. Create app: heroku create sppl-dashboard-[your-name]")
        print("4. Deploy: git init && git add . && git commit -m 'Initial commit'")
        print("5. Push: git push heroku main")
        print("6. Your app will be at: https://sppl-dashboard-[your-name].herokuapp.com")
        
    def deploy_to_render(self):
        """Deploy to Render (Free tier available)"""
        print("🚀 Deploying to Render...")
        
        # Create render.yaml
        render_config = {
            "services": [
                {
                    "type": "web",
                    "name": "sppl-dashboard",
                    "env": "python",
                    "plan": "free",
                    "buildCommand": "pip install -r requirements.txt",
                    "startCommand": "gunicorn --bind 0.0.0.0:$PORT main:app",
                    "envVars": [
                        {
                            "key": "FLASK_ENV",
                            "value": "production"
                        }
                    ]
                }
            ]
        }
        
        with open(self.base_dir / 'render.yaml', 'w') as f:
            json.dump(render_config, f, indent=2)
        
        print("📋 Files created for Render deployment:")
        print("  - render.yaml")
        print()
        print("🔧 Manual steps to complete Render deployment:")
        print("1. Go to https://render.com")
        print("2. Connect your GitHub repository")
        print("3. Create new Web Service")
        print("4. Select your repository")
        print("5. Your app will be at: https://sppl-dashboard.onrender.com")
        
    def deploy_to_railway(self):
        """Deploy to Railway (Free tier available)"""
        print("🚀 Deploying to Railway...")
        
        # Create railway.json
        railway_config = {
            "build": {
                "builder": "NIXPACKS"
            },
            "deploy": {
                "startCommand": "gunicorn --bind 0.0.0.0:$PORT main:app",
                "restartPolicyType": "ON_FAILURE",
                "restartPolicyMaxRetries": 10
            }
        }
        
        with open(self.base_dir / 'railway.json', 'w') as f:
            json.dump(railway_config, f, indent=2)
        
        print("📋 Files created for Railway deployment:")
        print("  - railway.json")
        print()
        print("🔧 Manual steps to complete Railway deployment:")
        print("1. Go to https://railway.app")
        print("2. Sign up with GitHub")
        print("3. Create new project from GitHub repo")
        print("4. Railway will auto-deploy")
        print("5. Your app will be at: https://[project-name].railway.app")
        
    def create_aws_deployment(self):
        """Create AWS deployment files"""
        print("🚀 Creating AWS deployment files...")
        
        # Create application.py for AWS Elastic Beanstalk
        aws_app_content = '''#!/usr/bin/env python3
"""
AWS Elastic Beanstalk entry point
"""
from main import app

# AWS Elastic Beanstalk expects the application object to be named 'application'
application = app

if __name__ == "__main__":
    application.run(debug=False)
'''
        
        with open(self.base_dir / 'application.py', 'w') as f:
            f.write(aws_app_content)
        
        # Create .ebextensions directory and config
        ebextensions_dir = self.base_dir / '.ebextensions'
        ebextensions_dir.mkdir(exist_ok=True)
        
        eb_config = '''option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: application.py
  aws:elasticbeanstalk:environment:proxy:staticfiles:
    /static: static
'''
        
        with open(ebextensions_dir / 'python.config', 'w') as f:
            f.write(eb_config)
        
        print("📋 Files created for AWS Elastic Beanstalk:")
        print("  - application.py")
        print("  - .ebextensions/python.config")
        print()
        print("🔧 Manual steps for AWS deployment:")
        print("1. Install AWS CLI and EB CLI")
        print("2. Configure AWS credentials")
        print("3. Run: eb init")
        print("4. Run: eb create sppl-dashboard")
        print("5. Your app will be at AWS-provided URL")
        
    def create_dockerfile_optimized(self):
        """Create optimized Dockerfile for cloud deployment"""
        dockerfile_content = '''FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \\
    gcc \\
    curl \\
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Set environment variables
ENV FLASK_ENV=production
ENV PYTHONPATH=/app

# Create non-root user
RUN useradd --create-home --shell /bin/bash sppl
RUN chown -R sppl:sppl /app
USER sppl

# Expose port (will be overridden by cloud provider)
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:5000/api/kpis || exit 1

# Run with gunicorn for production
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--timeout", "120", "main:app"]
'''
        
        with open(self.base_dir / 'Dockerfile.cloud', 'w') as f:
            f.write(dockerfile_content)
        
        print("📋 Created Dockerfile.cloud for cloud deployment")
        
    def deploy_to_fly_io(self):
        """Deploy to Fly.io (Free tier available)"""
        print("🚀 Deploying to Fly.io...")
        
        # Create fly.toml
        fly_config = '''app = "sppl-dashboard"
primary_region = "lax"

[build]
  dockerfile = "Dockerfile.cloud"

[env]
  FLASK_ENV = "production"

[http_service]
  internal_port = 5000
  force_https = true
  auto_stop_machines = true
  auto_start_machines = true

[[vm]]
  cpu_kind = "shared"
  cpus = 1
  memory_mb = 256
'''
        
        with open(self.base_dir / 'fly.toml', 'w') as f:
            f.write(fly_config)
        
        print("📋 Files created for Fly.io deployment:")
        print("  - fly.toml")
        print("  - Dockerfile.cloud")
        print()
        print("🔧 Manual steps to complete Fly.io deployment:")
        print("1. Install flyctl: https://fly.io/docs/getting-started/installing-flyctl/")
        print("2. Sign up: fly auth signup")
        print("3. Launch app: fly launch")
        print("4. Deploy: fly deploy")
        print("5. Your app will be at: https://sppl-dashboard.fly.dev")
        
    def create_netlify_deployment(self):
        """Create Netlify deployment (for static version)"""
        print("🚀 Creating Netlify deployment...")
        
        # Create netlify.toml
        netlify_config = '''[build]
  command = "echo 'Building static version...'"
  publish = "dist"

[context.production.environment]
  FLASK_ENV = "production"

[[redirects]]
  from = "/api/*"
  to = "/.netlify/functions/:splat"
  status = 200

[[redirects]]
  from = "/*"
  to = "/index.html"
  status = 200
'''
        
        with open(self.base_dir / 'netlify.toml', 'w') as f:
            f.write(netlify_config)
        
        print("📋 Files created for Netlify deployment:")
        print("  - netlify.toml")
        print()
        print("🔧 Note: Netlify is for static sites. For full Flask app, use other options.")
        
    def create_deployment_guide(self):
        """Create comprehensive deployment guide"""
        guide_content = '''# SPPL Dashboard - Cloud Deployment Guide

## 🌐 Public Deployment Options

### 1. 🆓 Free Cloud Platforms

#### Heroku (Recommended for beginners)
- **URL**: https://sppl-dashboard-[your-name].herokuapp.com
- **Steps**: 
  1. `heroku login`
  2. `heroku create sppl-dashboard-[your-name]`
  3. `git push heroku main`
- **Pros**: Easy setup, automatic HTTPS
- **Cons**: App sleeps after 30 minutes of inactivity

#### Render.com
- **URL**: https://sppl-dashboard.onrender.com
- **Steps**: Connect GitHub repo, auto-deploy
- **Pros**: Always-on free tier, automatic HTTPS
- **Cons**: Slower cold starts

#### Railway.app
- **URL**: https://[project-name].railway.app
- **Steps**: Connect GitHub, auto-deploy
- **Pros**: Fast deployment, good free tier
- **Cons**: Limited free usage

#### Fly.io
- **URL**: https://sppl-dashboard.fly.dev
- **Steps**: `fly launch` and `fly deploy`
- **Pros**: Fast global deployment, generous free tier
- **Cons**: Command-line focused

### 2. 💰 Paid Cloud Platforms

#### AWS Elastic Beanstalk
- **Steps**: Use `application.py` and `.ebextensions/`
- **Pros**: Scalable, integrated with AWS services
- **Cons**: More complex, requires AWS knowledge

#### Google Cloud Run
- **Steps**: Deploy Docker container
- **Pros**: Serverless, pay-per-use
- **Cons**: Requires Google Cloud account

#### DigitalOcean App Platform
- **Steps**: Connect GitHub repo
- **Pros**: Simple, good documentation
- **Cons**: No free tier

### 3. 📱 Offline Access Solutions

#### Progressive Web App (PWA)
- Add service worker for offline caching
- Cache static assets and API responses
- Users can access last-loaded data offline

#### Local Network Deployment
- Deploy on local server/Raspberry Pi
- Accessible via local WiFi: http://192.168.x.x:5000
- No internet required once deployed

#### Desktop App Conversion
- Use Electron or Tauri to create desktop app
- Includes Python backend bundled
- Completely offline operation

## 🚀 Quick Deploy Commands

### For Heroku:
```bash
# Install Heroku CLI first
heroku login
heroku create sppl-dashboard-yourname
git init
git add .
git commit -m "Initial commit"
git push heroku main
```

### For Fly.io:
```bash
# Install flyctl first
fly auth signup
fly launch
fly deploy
```

### For Railway:
```bash
# Connect GitHub repo at railway.app
# Automatic deployment
```

## 🔗 Public URLs (Examples)

After deployment, your dashboard will be accessible at:
- **Heroku**: https://sppl-dashboard-yourname.herokuapp.com
- **Render**: https://sppl-dashboard.onrender.com
- **Railway**: https://sppl-dashboard-production.railway.app
- **Fly.io**: https://sppl-dashboard.fly.dev

## 🛡️ Security for Public Deployment

1. **Environment Variables**: Set `SECRET_KEY` in cloud platform
2. **HTTPS**: All platforms provide automatic HTTPS
3. **Authentication**: Consider adding login system for sensitive data
4. **Rate Limiting**: Implement to prevent abuse
5. **Data Privacy**: Review what data is exposed publicly

## 📊 Offline Features

Even when deployed publicly, the dashboard includes:
- ✅ Local asset caching (CSS, JS, fonts)
- ✅ Progressive Web App capabilities
- ✅ Offline-first data visualization
- ✅ Local data processing with Pandas

## 🔄 Updating Your Deployment

### Git-based platforms (Heroku, Render, Railway):
```bash
git add .
git commit -m "Update dashboard"
git push heroku main  # or origin main for auto-deploy platforms
```

### Docker-based platforms (Fly.io):
```bash
fly deploy
```

## 📱 Mobile Access

All deployed versions are mobile-responsive:
- Touch-friendly interface
- Responsive charts
- Mobile navigation
- Fast loading on mobile networks

## 🆘 Troubleshooting

### Common Issues:
1. **Port Issues**: Cloud platforms set PORT automatically
2. **Static Files**: Ensure static files are properly served
3. **Database**: Use cloud database for persistent data
4. **Logs**: Check platform-specific logs for errors

### Performance Tips:
1. Use gunicorn with 2-4 workers
2. Enable gzip compression
3. Cache static assets
4. Optimize image sizes
5. Use CDN for global access
'''
        
        with open(self.base_dir / 'DEPLOYMENT_GUIDE.md', 'w', encoding='utf-8') as f:
            f.write(guide_content)
        
        print("📋 Created comprehensive deployment guide: DEPLOYMENT_GUIDE.md")
        
    def run_deployment_wizard(self):
        """Interactive deployment wizard"""
        print("🧙‍♂️ SPPL Dashboard Deployment Wizard")
        print("=" * 50)
        print()
        
        print("Choose your deployment option:")
        print("1. 🆓 Heroku (Free, easy)")
        print("2. 🆓 Render.com (Free, always-on)")
        print("3. 🆓 Railway.app (Free, fast)")
        print("4. 🆓 Fly.io (Free, global)")
        print("5. 💰 AWS Elastic Beanstalk (Paid, scalable)")
        print("6. 🐳 Docker deployment files")
        print("7. 📚 Create all deployment files")
        print()
        
        try:
            choice = input("Enter your choice (1-7): ").strip()
            
            if choice == "1":
                self.deploy_to_heroku()
            elif choice == "2":
                self.deploy_to_render()
            elif choice == "3":
                self.deploy_to_railway()
            elif choice == "4":
                self.create_dockerfile_optimized()
                self.deploy_to_fly_io()
            elif choice == "5":
                self.create_aws_deployment()
            elif choice == "6":
                self.create_dockerfile_optimized()
            elif choice == "7":
                self.deploy_to_heroku()
                self.deploy_to_render()
                self.deploy_to_railway()
                self.deploy_to_fly_io()
                self.create_aws_deployment()
                self.create_netlify_deployment()
                self.create_dockerfile_optimized()
                self.create_deployment_guide()
                print("\n🎉 All deployment files created!")
            else:
                print("Invalid choice. Creating all deployment files...")
                self.run_deployment_wizard()
                
        except KeyboardInterrupt:
            print("\n\n👋 Deployment wizard cancelled.")
            return

def main():
    deployer = CloudDeployer()
    deployer.run_deployment_wizard()

if __name__ == '__main__':
    main()
