#!/usr/bin/env python3
"""
AWS Elastic Beanstalk entry point
"""
from main import app

# AWS Elastic Beanstalk expects the application object to be named 'application'
application = app

if __name__ == "__main__":
    application.run(debug=False)
