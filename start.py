"""
Simple startup script for the Water Quality Monitoring System Backend
"""

import os
import sys

# Set environment variables if not already set
os.environ.setdefault('SECRET_KEY', 'your_secret_key_here_change_this_in_production')
os.environ.setdefault('MONGODB_URI', 'mongodb://localhost:27017/water_quality_db')
os.environ.setdefault('MAIL_USERNAME', '99220041968@klu.ac.in')
os.environ.setdefault('MAIL_PASSWORD', 'your_app_password_here')
os.environ.setdefault('ADMIN_EMAIL', '99220041968@klu.ac.in')
os.environ.setdefault('THINGSPEAK_CHANNEL_ID', 'default_channel_id')
os.environ.setdefault('THINGSPEAK_READ_API_KEY', 'default_api_key')
os.environ.setdefault('FLASK_DEBUG', 'True')

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import and run the app
from app import create_app

if __name__ == '__main__':
    app = create_app()
    
    # Get port from environment variable or use default
    port = int(os.environ.get('PORT', 5000))
    
    print("=" * 50)
    print("Water Quality Monitoring System - Backend")
    print("=" * 50)
    print(f"Starting server on http://localhost:{port}")
    print("Make sure MongoDB is running on localhost:27017")
    print("=" * 50)
    
    # Run the application
    app.run(
        host='0.0.0.0',
        port=port,
        debug=True
    )
