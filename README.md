# 🚀 SPPL Project Management Dashboard

A comprehensive web-based dashboard for tracking projects, budgets, and team performance. Built with Flask and designed for both online and offline deployment.

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3+-green.svg)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Deployment](https://img.shields.io/badge/Deploy-Ready-brightgreen.svg)](#deployment)

![Dashboard Preview](https://via.placeholder.com/800x400/0d6efd/ffffff?text=SPPL+Dashboard)

## 🌟 Live Demo

**🔗 Public URLs** (after deployment):
- **Render.com**: https://sppl-dashboard.onrender.com
- **Heroku**: https://sppl-dashboard-[name].herokuapp.com  
- **Railway**: https://sppl-dashboard.railway.app
- **Fly.io**: https://sppl-dashboard.fly.dev

## 🌟 Features

- **Real-time Project Tracking**: Monitor project status, delays, and progress
- **Budget Analysis**: Track budget utilization and variances
- **Team Workload**: Visualize team distribution and responsibilities
- **Interactive Charts**: Dynamic charts using Chart.js
- **Automated Reports**: Generate weekly and monthly reports
- **Offline Support**: Works without internet connectivity
- **Responsive Design**: Mobile-friendly interface
- **Docker Ready**: Easy containerized deployment

## 🚀 Quick Start

### Option 1: Automated Deployment (Recommended)

1. **Run the deployment script:**
   ```bash
   python deploy.py
   ```

2. **Start the dashboard:**
   - **Windows**: Double-click `run_dashboard.bat`
   - **Linux/Mac**: Run `./run_dashboard.sh`

3. **Access the dashboard:**
   Open http://localhost:5000 in your browser

### Option 2: Manual Setup

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment for offline mode:**
   ```bash
   # Windows
   set FLASK_ENV=offline
   
   # Linux/Mac
   export FLASK_ENV=offline
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

### Option 3: Docker Deployment

1. **Build and run with Docker Compose:**
   ```bash
   docker-compose up -d
   ```

2. **Access the dashboard:**
   Open http://localhost:5000

## 📋 System Requirements

- **Python**: 3.7+ (3.9+ recommended)
- **RAM**: Minimum 512MB, Recommended 1GB+
- **Storage**: 100MB free space
- **Browser**: Chrome, Firefox, Safari, Edge (latest versions)
- **Network**: Optional (for CDN resources in online mode)

## 🔧 Configuration

The application supports multiple deployment modes:

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FLASK_ENV` | Deployment environment | `development` |
| `SECRET_KEY` | Flask secret key | Auto-generated |

### Deployment Modes

1. **Development Mode** (`FLASK_ENV=development`)
   - Debug enabled
   - Uses CDN resources
   - Template auto-reload

2. **Offline Mode** (`FLASK_ENV=offline`)
   - Local assets only
   - No internet required
   - Production optimized

3. **Production Mode** (`FLASK_ENV=production`)
   - Security headers
   - Error logging
   - Performance optimized

## 📊 Dashboard Sections

### 1. KPI Cards
- Total Projects
- Active Projects  
- Delayed Projects
- Budget Utilization

### 2. Interactive Charts
- Project Status Distribution (Pie Chart)
- Team Workload Distribution (Bar Chart)
- Budget vs Actual Analysis (Comparison Chart)

### 3. Quick Actions
- Generate Weekly Reports
- Generate Monthly Reports
- Send Email Alerts
- View Project Details

### 4. Critical Alerts
- Project delays
- Budget variances
- System notifications

## 🗂️ Data Sources & Privacy

### 🔒 Private Data (Your Real Data)
- `bd_daily_report.csv` - Your actual project data (kept private)
- `individual_budget.csv` - Your actual budget data (kept private)

### 📊 Public Demo Data (Repository Includes)
- `bd_daily_report_sample.csv` - Anonymized sample data
- `individual_budget_sample.csv` - Demo budget data

### 🛡️ Privacy Protection
- **Real data files are gitignored** - never committed to repository
- **App auto-detects** available data (real vs sample)
- **Sample data used** for public deployments and demos
- **Your sensitive information stays private**

📚 **See [DATA_PRIVACY.md](DATA_PRIVACY.md) for detailed privacy and security information.**

## 🔧 Customization

### Adding New Projects

1. Update `bd_daily_report.csv` with new project data
2. Restart the application or use the refresh button

### Modifying Budget Categories

1. Update the `load_budget_data()` function in `main.py`
2. Add new categories to the budget items list

### Styling Changes

1. Edit `static/style.css` for visual modifications
2. Modify `templates/index.html` or `templates/index_offline.html` for layout changes

## 🚀 Production Deployment

### Server Deployment

1. **Use Gunicorn for production:**
   ```bash
   gunicorn --bind 0.0.0.0:5000 --workers 4 main:app
   ```

2. **Set up reverse proxy (Nginx example):**
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://127.0.0.1:5000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

### Cloud Deployment

#### AWS EC2
1. Launch EC2 instance (t2.micro sufficient)
2. Install Python and dependencies
3. Upload application files
4. Run deployment script
5. Configure security groups for port 5000

#### Google Cloud Platform
1. Create Compute Engine instance
2. Follow server deployment steps
3. Configure firewall rules

#### Azure VM
1. Create virtual machine
2. Install dependencies
3. Deploy application
4. Configure network security group

### Docker Production

1. **Multi-stage build for optimization:**
   ```dockerfile
   FROM python:3.9-slim as builder
   # Build dependencies
   FROM python:3.9-alpine as runner
   # Runtime image
   ```

2. **Use Docker Swarm or Kubernetes for scaling**

## 🔒 Security Considerations

### Production Security Checklist

- [ ] Change default secret key
- [ ] Enable HTTPS with SSL certificates
- [ ] Set up firewall rules
- [ ] Regular security updates
- [ ] Monitor access logs
- [ ] Backup data files regularly

### Environment Variables for Production

```bash
export SECRET_KEY="your-super-secret-key-here"
export FLASK_ENV=production
```

## 🐛 Troubleshooting

### Common Issues

1. **Port 5000 already in use:**
   ```bash
   # Find process using port 5000
   netstat -tulpn | grep :5000
   # Kill the process or use different port
   ```

2. **Python dependencies missing:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **CSV file not found:**
   - Ensure CSV files are in the root directory
   - Check file permissions
   - Verify file format matches expected structure

4. **Charts not loading:**
   - Check browser console for JavaScript errors
   - Ensure Chart.js is properly loaded
   - Verify API endpoints are responding

### Offline Mode Issues

1. **Assets not loading:**
   - Run `python deploy.py` to download offline assets
   - Check `static/` directory for required files

2. **Fonts not displaying:**
   - Download Font Awesome fonts manually
   - Update CSS paths if needed

## 📱 Mobile Access

The dashboard is fully responsive and optimized for mobile devices:
- Touch-friendly interface
- Responsive charts
- Mobile navigation
- Optimized loading times

## 🔄 Updates and Maintenance

### Regular Updates

1. **Update project data:**
   - Replace CSV files with new data
   - Click refresh button in dashboard

2. **Software updates:**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

3. **Security patches:**
   - Monitor Python security advisories
   - Update dependencies regularly

### Backup Strategy

1. **Data backup:**
   ```bash
   # Backup CSV files
   cp bd_daily_report.csv bd_daily_report_backup_$(date +%Y%m%d).csv
   cp individual_budget.csv individual_budget_backup_$(date +%Y%m%d).csv
   ```

2. **Application backup:**
   ```bash
   # Create complete backup
   tar -czf sppl_dashboard_backup_$(date +%Y%m%d).tar.gz .
   ```

## 🤝 Support

### Getting Help

1. **Documentation**: Check this README first
2. **Issues**: Create GitHub issue with details
3. **Email**: Contact system administrator

### Reporting Bugs

When reporting bugs, include:
- Operating system and version
- Python version
- Error messages or screenshots
- Steps to reproduce the issue

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Flask** - Web framework
- **Chart.js** - Interactive charts
- **Bootstrap** - UI framework
- **Font Awesome** - Icons
- **Pandas** - Data processing

---

**SPPL Project Management Dashboard** - Built with ❤️ for efficient project tracking and management.