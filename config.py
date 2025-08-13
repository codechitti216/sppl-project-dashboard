#!/usr/bin/env python3
"""
SPPL Dashboard Configuration
Handles deployment settings and environment configurations
"""

import os
from datetime import timedelta

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'sppl_dashboard_2025_production'
    
    # Database configuration (if needed in future)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Session configuration
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
    
    # CORS settings
    CORS_ORIGINS = ['http://localhost:5000', 'http://127.0.0.1:5000']
    
    # File upload settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Dashboard settings
    AUTO_REFRESH_INTERVAL = 300  # 5 minutes
    OFFLINE_MODE = False

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    OFFLINE_MODE = False
    TEMPLATE_AUTO_RELOAD = True

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    OFFLINE_MODE = True
    
    # Security headers
    SECURITY_HEADERS = {
        'X-Content-Type-Options': 'nosniff',
        'X-Frame-Options': 'DENY',
        'X-XSS-Protection': '1; mode=block',
        'Strict-Transport-Security': 'max-age=31536000; includeSubDomains'
    }

class OfflineConfig(Config):
    """Offline deployment configuration"""
    DEBUG = False
    OFFLINE_MODE = True
    TEMPLATE_FOLDER = 'templates'
    STATIC_FOLDER = 'static'

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'offline': OfflineConfig,
    'default': DevelopmentConfig
}

def get_config():
    """Get configuration based on environment"""
    env = os.environ.get('FLASK_ENV', 'default')
    return config.get(env, config['default'])
