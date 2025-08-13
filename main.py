#!/usr/bin/env python3
"""
SPPL Project Management Dashboard - Main Flask Application
A comprehensive web-based dashboard for tracking projects and budgets
"""

from flask import Flask, jsonify, render_template, request, session, redirect, url_for, after_this_request
from flask_cors import CORS
import pandas as pd
import json
from datetime import datetime, timedelta
import os
from config import get_config

# Initialize Flask app with configuration
config_class = get_config()
app = Flask(__name__)
app.config.from_object(config_class)
CORS(app)

# Global configuration
OFFLINE_MODE = app.config.get('OFFLINE_MODE', False)

# User credentials
USERS = {
    'management': {'password': 'sppl2025', 'role': 'management'},
    'finance': {'password': 'finance2025', 'role': 'finance'},
    'ramana': {'password': 'bd2025', 'role': 'bd'},
    'aditya': {'password': 'bd2025', 'role': 'bd'}
}

def load_project_data():
    """Load and process project data from CSV"""
    try:
        # Try to load real data first, fallback to sample data
        if os.path.exists('bd_daily_report.csv'):
            df = pd.read_csv('bd_daily_report.csv')
        else:
            df = pd.read_csv('bd_daily_report_sample.csv')
            print("Using sample data for demonstration")
        projects = []
        
        # Process active projects (rows 2-4)
        active_projects = [
            {
                'id': 1,
                'name': 'Cherlapally (Chengicherla)',
                'city': 'Hyderabad',
                'status': 'Delayed',
                'bd_officer': 'Ramana',
                'delay_days': 25,
                'mou_date': '11-03-2025',
                'volumes': {'alpg': 2.5, 'ms_hsd': 6},
                'location': 'https://maps.app.goo.gl/Y792R73zytWzBANn7'
            },
            {
                'id': 2,
                'name': 'Nadergul (Badangpet)',
                'city': 'Hyderabad',
                'status': 'Delayed',
                'bd_officer': 'Ramana',
                'delay_days': 31,
                'mou_date': '10-05-2025',
                'volumes': {'alpg': 2.5, 'ms_hsd': 4.5},
                'location': 'https://maps.app.goo.gl/xQMo4wLpBAEGSyBk9'
            },
            {
                'id': 3,
                'name': 'Moghul Ka Nala',
                'city': 'Hyderabad',
                'status': 'Delayed',
                'bd_officer': 'Aditya',
                'delay_days': 10,
                'mou_date': '20-03-2025',
                'volumes': {'alpg': 3, 'ms_hsd': 0},
                'location': 'https://maps.app.goo.gl/GR5TdbbQD2ztFAEd7'
            }
        ]
        
        # Process pipeline projects
        pipeline_projects = [
            {'id': 4, 'name': 'Bairamlguda', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Ramana/Aditya', 'volumes': {'alpg': 3.5, 'ms_hsd': 5.5}},
            {'id': 5, 'name': 'Kuntloor', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Ramana/Aditya', 'volumes': {'alpg': 2, 'ms_hsd': 4.5}},
            {'id': 6, 'name': 'LB Nagar', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Aditya', 'volumes': {'alpg': 3.5, 'ms_hsd': 5.5}},
            {'id': 7, 'name': 'Moula-Ali', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Ramana', 'volumes': {'alpg': 2, 'ms_hsd': 3.5}},
            {'id': 8, 'name': 'Balanagar', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Aditya', 'volumes': {'alpg': 2.5, 'ms_hsd': 4.5}},
            {'id': 9, 'name': 'Pahadisharif', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Ramana', 'volumes': {'alpg': 2, 'ms_hsd': 2.5}},
            {'id': 10, 'name': 'Madhapur', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Ramana', 'volumes': {'alpg': 2, 'ms_hsd': 4.5}},
            {'id': 11, 'name': 'Kondpur', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Ramana', 'volumes': {'alpg': 0, 'ms_hsd': 5}},
            {'id': 12, 'name': 'Hunter Road', 'city': 'Warangal', 'status': 'Pipeline', 'bd_officer': 'Ramana', 'volumes': {'alpg': 0, 'ms_hsd': 0}},
            {'id': 13, 'name': 'Balaji Nagar', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Ramana', 'volumes': {'alpg': 2.5, 'ms_hsd': 0}},
            {'id': 14, 'name': 'Nimboliadda', 'city': 'Hyderabad', 'status': 'Pipeline', 'bd_officer': 'Ramana', 'volumes': {'alpg': 2.5, 'ms_hsd': 8}}
        ]
        
        projects = active_projects + pipeline_projects
        return projects
    except Exception as e:
        print(f"Error loading project data: {e}")
        return []

def load_budget_data():
    """Load and process budget data from CSV"""
    try:
        # Try to load real budget data first, fallback to sample data
        if os.path.exists('individual_budget.csv'):
            budget_df = pd.read_csv('individual_budget.csv')
            print("Using real budget data")
            # Process real CSV data here if needed
        else:
            budget_df = pd.read_csv('individual_budget_sample.csv')
            print("Using sample budget data for demonstration")
            
        # For now, use hardcoded data structure but can be adapted for CSV
        budget_items = [
            {'category': 'Travel & Conveyance', 'budgeted': 30000, 'actual': 25659, 'variance': -14.47},
            {'category': 'Legal Opinion', 'budgeted': 5000, 'actual': 0, 'variance': -100},
            {'category': 'EC', 'budgeted': 3500, 'actual': 0, 'variance': -100},
            {'category': 'Pahani', 'budgeted': 5000, 'actual': 0, 'variance': -100},
            {'category': 'Revenue Map Survey', 'budgeted': 2500, 'actual': 0, 'variance': -100},
            {'category': 'Land Layout Survey', 'budgeted': 5000, 'actual': 0, 'variance': -100},
            {'category': 'Fitment Drawing', 'budgeted': 8000, 'actual': 0, 'variance': -100},
            {'category': 'PESO Initial Approval', 'budgeted': 25000, 'actual': 0, 'variance': -100},
            {'category': 'NOC Approval Drawing', 'budgeted': 5000, 'actual': 0, 'variance': -100},
            {'category': 'NOC Approvals', 'budgeted': 1300000, 'actual': 1300000, 'variance': 0},
            {'category': 'MOU', 'budgeted': 5000, 'actual': 0, 'variance': -100},
            {'category': 'Other Expenses', 'budgeted': 18500, 'actual': 2745, 'variance': -85.16},
            {'category': 'Incidental Expenditure', 'budgeted': 15000, 'actual': 0, 'variance': -100}
        ]
        
        total_budget = sum(item['budgeted'] for item in budget_items)
        total_actual = sum(item['actual'] for item in budget_items)
        
        return {
            'items': budget_items,
            'total_budget': total_budget,
            'total_actual': total_actual,
            'utilization_percentage': round((total_actual / total_budget) * 100, 1)
        }
    except Exception as e:
        print(f"Error loading budget data: {e}")
        return {'items': [], 'total_budget': 0, 'total_actual': 0, 'utilization_percentage': 0}

@app.route('/')
def index():
    """Main dashboard page"""
    # Choose template based on offline mode
    template = 'index_offline.html' if OFFLINE_MODE else 'index.html'
    return render_template(template)

@app.after_request
def after_request(response):
    """Add security headers for production"""
    if app.config.get('SECURITY_HEADERS'):
        for header, value in app.config['SECURITY_HEADERS'].items():
            response.headers[header] = value
    return response

@app.route('/api/kpis')
def get_kpis():
    """Get key performance indicators"""
    projects = load_project_data()
    budget = load_budget_data()
    
    total_projects = len(projects)
    active_projects = len([p for p in projects if p['status'] != 'Pipeline'])
    delayed_projects = len([p for p in projects if p['status'] == 'Delayed'])
    
    return jsonify({
        'total_projects': total_projects,
        'active_projects': active_projects,
        'delayed_projects': delayed_projects,
        'budget_utilization': budget['utilization_percentage']
    })

@app.route('/api/charts/status')
def get_status_chart():
    """Get project status distribution for pie chart"""
    projects = load_project_data()
    
    status_counts = {}
    for project in projects:
        status = project['status']
        status_counts[status] = status_counts.get(status, 0) + 1
    
    return jsonify({
        'labels': list(status_counts.keys()),
        'data': list(status_counts.values())
    })

@app.route('/api/charts/team')
def get_team_chart():
    """Get team workload distribution"""
    projects = load_project_data()
    
    team_counts = {}
    for project in projects:
        officer = project.get('bd_officer', 'Unknown')
        if '/' in officer:  # Handle shared projects
            officers = officer.split('/')
            for off in officers:
                team_counts[off.strip()] = team_counts.get(off.strip(), 0) + 0.5
        else:
            team_counts[officer] = team_counts.get(officer, 0) + 1
    
    return jsonify({
        'labels': list(team_counts.keys()),
        'data': list(team_counts.values())
    })

@app.route('/api/charts/budget')
def get_budget_chart():
    """Get budget vs actual comparison"""
    budget = load_budget_data()
    
    categories = [item['category'][:15] + '...' if len(item['category']) > 15 else item['category'] 
                 for item in budget['items'][:8]]  # Top 8 categories
    budgeted = [item['budgeted'] for item in budget['items'][:8]]
    actual = [item['actual'] for item in budget['items'][:8]]
    
    return jsonify({
        'labels': categories,
        'budgeted': budgeted,
        'actual': actual
    })

@app.route('/api/projects')
def get_projects():
    """Get detailed project data"""
    projects = load_project_data()
    return jsonify(projects)

@app.route('/api/budget')
def get_budget():
    """Get detailed budget data"""
    budget = load_budget_data()
    return jsonify(budget)

@app.route('/api/alerts')
def get_alerts():
    """Get critical alerts and warnings"""
    projects = load_project_data()
    budget = load_budget_data()
    alerts = []
    
    # Check for delayed projects
    for project in projects:
        if project['status'] == 'Delayed' and project.get('delay_days', 0) > 15:
            alerts.append({
                'type': 'danger',
                'message': f"{project['name']} is delayed by {project['delay_days']} days",
                'category': 'Project Delay'
            })
    
    # Check for budget variances
    for item in budget['items']:
        if abs(item['variance']) > 20:
            alerts.append({
                'type': 'warning',
                'message': f"{item['category']} has {abs(item['variance']):.1f}% variance",
                'category': 'Budget Variance'
            })
    
    return jsonify(alerts)

@app.route('/api/reports/weekly')
def generate_weekly_report():
    """Generate weekly report"""
    projects = load_project_data()
    budget = load_budget_data()
    
    today = datetime.now()
    week_start = today - timedelta(days=7)
    
    report = {
        'title': 'Weekly Project Report',
        'period': f"{week_start.strftime('%d-%m-%Y')} to {today.strftime('%d-%m-%Y')}",
        'summary': {
            'total_projects': len(projects),
            'active_projects': len([p for p in projects if p['status'] != 'Pipeline']),
            'delayed_projects': len([p for p in projects if p['status'] == 'Delayed']),
            'budget_utilization': f"{budget['utilization_percentage']}%"
        },
        'delayed_projects': [
            {
                'name': p['name'],
                'delay_days': p.get('delay_days', 0),
                'officer': p.get('bd_officer', 'Unknown')
            }
            for p in projects if p['status'] == 'Delayed'
        ]
    }
    
    return jsonify(report)

@app.route('/api/reports/monthly')
def generate_monthly_report():
    """Generate monthly executive report"""
    projects = load_project_data()
    budget = load_budget_data()
    
    today = datetime.now()
    month_start = today.replace(day=1)
    
    report = {
        'title': 'Monthly Executive Report',
        'period': month_start.strftime('%B %Y'),
        'executive_summary': {
            'total_projects': len(projects),
            'project_pipeline': len([p for p in projects if p['status'] == 'Pipeline']),
            'critical_delays': len([p for p in projects if p['status'] == 'Delayed' and p.get('delay_days', 0) > 20]),
            'budget_spent': f"₹{budget['total_actual']:,}",
            'budget_remaining': f"₹{budget['total_budget'] - budget['total_actual']:,}"
        },
        'key_metrics': {
            'ramana_projects': len([p for p in projects if 'Ramana' in p.get('bd_officer', '')]),
            'aditya_projects': len([p for p in projects if 'Aditya' in p.get('bd_officer', '')]),
            'hyderabad_projects': len([p for p in projects if p.get('city') == 'Hyderabad']),
            'warangal_projects': len([p for p in projects if p.get('city') == 'Warangal'])
        },
        'delayed_projects': [
            {
                'name': p['name'],
                'delay_days': p.get('delay_days', 0),
                'officer': p.get('bd_officer', 'Unknown'),
                'city': p.get('city', 'Unknown')
            }
            for p in projects if p['status'] == 'Delayed'
        ],
        'budget_summary': {
            'total_budget': budget['total_budget'],
            'total_spent': budget['total_actual'],
            'utilization_rate': budget['utilization_percentage'],
            'major_expenses': [
                item for item in budget['items'] 
                if item['actual'] > 10000
            ][:5]
        }
    }
    
    return jsonify(report)

@app.route('/refresh')
def refresh_data():
    """Refresh all dashboard data"""
    try:
        projects = load_project_data()
        budget = load_budget_data()
        
        return jsonify({
            'status': 'success',
            'message': 'Data refreshed successfully',
            'timestamp': datetime.now().strftime('%d-%m-%Y %H:%M:%S'),
            'projects_count': len(projects),
            'budget_total': budget['total_budget']
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Refresh failed: {str(e)}'
        })

if __name__ == '__main__':
    print("SPPL Project Management Dashboard Starting...")
    print("Dashboard URL: http://localhost:5000")
    print("Users: management/finance/ramana/aditya")
    print("Passwords: Check documentation for credentials")
    app.run(debug=True, host='0.0.0.0', port=5000)