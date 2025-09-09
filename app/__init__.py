"""
Water Quality Monitoring System - Backend Application
Simple Flask application factory maintaining all original functionality
"""

from flask import Flask
from flask_cors import CORS
from flask_pymongo import PyMongo
from flask_mail import Mail
from flask_login import LoginManager
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize extensions
mongo = PyMongo()
mail = Mail()
login_manager = LoginManager()

def create_app():
    """Application factory pattern - simple and clean"""
    app = Flask(__name__)
    
    # Basic configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your_secret_key')
    app.config['MONGO_URI'] = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/water_quality_db')
    
    # Email configuration (same as original)
    app.config['MAIL_SERVER'] = 'smtp.gmail.com'
    app.config['MAIL_PORT'] = 587
    app.config['MAIL_USE_TLS'] = True
    app.config['MAIL_USE_SSL'] = False
    app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME', '99220041968@klu.ac.in')
    app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD', 'your_app_password_here')
    app.config['MAIL_DEFAULT_SENDER'] = ('Water Quality System', app.config['MAIL_USERNAME'])
    app.config['ADMIN_EMAIL'] = os.getenv('ADMIN_EMAIL', '99220041968@klu.ac.in')
    app.config['MAIL_DEBUG'] = True
    app.config['MAIL_SUPPRESS_SEND'] = False
    
    # ThingSpeak configuration (same as original)
    app.config['THINGSPEAK_CHANNEL_ID'] = os.getenv('THINGSPEAK_CHANNEL_ID', 'default_channel_id')
    app.config['THINGSPEAK_READ_API_KEY'] = os.getenv('THINGSPEAK_READ_API_KEY', 'default_api_key')
    
    # Initialize extensions with app
    mongo.init_app(app)
    mail.init_app(app)
    login_manager.init_app(app)
    CORS(app, origins=['http://localhost:3000', 'http://localhost:3001'])
    
    # Configure login manager (same as original)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    # Register blueprints
    from app.api.auth import auth_bp
    from app.api.water_quality import water_quality_bp
    from app.api.admin import admin_bp
    from app.api.users import users_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(water_quality_bp, url_prefix='/api/water-quality')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    app.register_blueprint(users_bp, url_prefix='/api/users')
    
    # Initialize database with original logic
    from app.models.user import User
    from app.models.wqi_config import WQIConfig
    
    with app.app_context():
        # Create default admin user if not exists (same as original)
        admin = User.find_by_username('Vasu')
        if not admin:
            admin = User.create_user(
                username='Vasu',
                email='vasu@example.com',
                password='Vasu@2219',
                is_admin=True,
                thingspeak_channel_id=app.config['THINGSPEAK_CHANNEL_ID'],
                thingspeak_read_api_key=app.config['THINGSPEAK_READ_API_KEY'],
                password_reset_attempts=0,
                last_password_reset=None
            )
            print("Database initialized successfully!")
        
        # Initialize WQI configurations (same as original)
        WQIConfig.initialize_default_configs()
    
    return app
