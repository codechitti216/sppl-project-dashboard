# 🔒 Data Privacy & Configuration Guide

## 📊 Data Files Structure

### Private Data Files (NOT in repository)
- `bd_daily_report.csv` - Your real project data
- `individual_budget.csv` - Your real budget data

### Sample Data Files (Public in repository)
- `bd_daily_report_sample.csv` - Anonymized demo data
- `individual_budget_sample.csv` - Sample budget data

## 🔐 Privacy Protection

### ✅ What's Protected
- **Real project names** and sensitive details
- **Actual budget figures** and financial data
- **Specific locations** and coordinates
- **Officer names** and personal information
- **Client information** and contracts

### 📊 What's Public (Demo Data)
- **Application structure** and functionality
- **Dashboard layout** and features
- **Sample data format** for reference
- **Code and deployment files**

## 🛠️ How to Use Your Real Data

### For Local Development
1. **Keep your real CSV files** in the project directory:
   ```
   bd_daily_report.csv          (your real data)
   individual_budget.csv        (your real data)
   ```

2. **The app automatically detects** and uses real data when available

3. **Sample data is used** only when real files are missing

### For Public Deployment
1. **Upload real data** to your deployment platform via environment variables or secure file upload
2. **Use platform-specific** secure storage:
   - **Heroku**: Config vars or Heroku Postgres
   - **Render**: Environment files or database
   - **Railway**: Volume mounts or database
   - **AWS**: S3 private buckets or RDS

## 🚀 Deployment Options

### Option 1: Environment Variables (Recommended)
Convert CSV data to environment variables for secure cloud deployment:

```python
# In your deployment, set environment variables:
PROJECT_DATA='[{"name":"Real Project", "status":"Active"}]'
BUDGET_DATA='[{"category":"Real Category", "amount":50000}]'
```

### Option 2: Secure Database
Use cloud databases for sensitive data:
- **PostgreSQL** (Heroku Postgres, AWS RDS)
- **MySQL** (AWS RDS, Google Cloud SQL)
- **MongoDB** (MongoDB Atlas)

### Option 3: Private File Storage
Use secure cloud storage:
- **AWS S3** with private buckets
- **Google Cloud Storage** with access controls
- **Azure Blob Storage** with private containers

## 🔧 Configuration Settings

### Demo Mode (Public Deployment)
```python
# Uses sample data for public demos
DEMO_MODE = True
```

### Production Mode (Private Deployment)
```python
# Uses real data for internal use
DEMO_MODE = False
```

## 📁 File Structure

```
sppl-project-dashboard/
├── bd_daily_report.csv          # ❌ Private (gitignored)
├── individual_budget.csv        # ❌ Private (gitignored)
├── bd_daily_report_sample.csv   # ✅ Public (demo data)
├── individual_budget_sample.csv # ✅ Public (demo data)
├── main.py                      # ✅ Public (auto-detects data)
├── .gitignore                   # ✅ Protects private files
└── ...
```

## 🛡️ Security Best Practices

### ✅ Do's
- ✅ Keep real data files local
- ✅ Use environment variables for sensitive config
- ✅ Use HTTPS for all deployments
- ✅ Regularly update dependencies
- ✅ Monitor access logs

### ❌ Don'ts
- ❌ Never commit real CSV files to Git
- ❌ Don't hardcode sensitive data in code
- ❌ Don't use real data in public demos
- ❌ Don't share deployment credentials

## 🔄 Data Update Process

### For Local Development
1. Replace your local CSV files with updated data
2. Restart the application
3. Data is automatically refreshed

### For Production Deployment
1. Update environment variables or database
2. Redeploy the application
3. Or use the built-in refresh endpoint: `/refresh`

## 📞 Support

### Data Format Questions
- Check `*_sample.csv` files for expected format
- Ensure column names match exactly
- Use UTF-8 encoding for CSV files

### Deployment Security
- Follow platform-specific security guides
- Use platform's recommended practices for sensitive data
- Enable monitoring and alerts

---

🔒 **Your sensitive data stays private while the dashboard remains publicly deployable for demonstrations!**
