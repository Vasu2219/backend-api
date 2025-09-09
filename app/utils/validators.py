"""
Validation utility functions
"""

import re
from app.utils.helpers import is_valid_email

def validate_registration_data(data):
    """Validate user registration data"""
    errors = []
    
    username = data.get('username', '').strip()
    email = data.get('email', '').strip()
    password = data.get('password', '')
    
    if not username:
        errors.append('Username is required')
    elif len(username) < 3:
        errors.append('Username must be at least 3 characters long')
    elif len(username) > 50:
        errors.append('Username must be less than 50 characters')
    
    if not email:
        errors.append('Email is required')
    elif not is_valid_email(email):
        errors.append('Invalid email format')
    
    if not password:
        errors.append('Password is required')
    elif len(password) < 6:
        errors.append('Password must be at least 6 characters long')
    
    return errors

def validate_login_data(data):
    """Validate user login data"""
    errors = []
    
    username = data.get('username', '').strip()
    password = data.get('password', '')
    
    if not username:
        errors.append('Username is required')
    
    if not password:
        errors.append('Password is required')
    
    return errors

def validate_password_change_data(data):
    """Validate password change data"""
    errors = []
    
    current_password = data.get('currentPassword', '')
    new_password = data.get('newPassword', '')
    confirm_password = data.get('confirmPassword', '')
    
    if not current_password:
        errors.append('Current password is required')
    
    if not new_password:
        errors.append('New password is required')
    elif len(new_password) < 6:
        errors.append('New password must be at least 6 characters long')
    
    if not confirm_password:
        errors.append('Confirm password is required')
    elif new_password != confirm_password:
        errors.append('New passwords do not match')
    
    return errors

def validate_wqi_config_data(data):
    """Validate WQI configuration data"""
    errors = []
    
    min_value = data.get('min_value')
    max_value = data.get('max_value')
    weight = data.get('weight')
    
    if min_value is None:
        errors.append('Minimum value is required')
    elif not isinstance(min_value, (int, float)):
        errors.append('Minimum value must be a number')
    elif min_value < 0:
        errors.append('Minimum value must be non-negative')
    
    if max_value is None:
        errors.append('Maximum value is required')
    elif not isinstance(max_value, (int, float)):
        errors.append('Maximum value must be a number')
    elif max_value < 0:
        errors.append('Maximum value must be non-negative')
    
    if min_value is not None and max_value is not None and min_value >= max_value:
        errors.append('Maximum value must be greater than minimum value')
    
    if weight is None:
        errors.append('Weight is required')
    elif not isinstance(weight, (int, float)):
        errors.append('Weight must be a number')
    elif weight < 0 or weight > 1:
        errors.append('Weight must be between 0 and 1')
    
    return errors

def validate_water_quality_input(data):
    """Validate water quality input data"""
    errors = []
    
    ph = data.get('ph')
    tds = data.get('tds')
    turbidity = data.get('turbidity')
    
    if ph is None:
        errors.append('pH is required')
    elif not isinstance(ph, (int, float)):
        errors.append('pH must be a number')
    elif ph < 0 or ph > 14:
        errors.append('pH must be between 0 and 14')
    
    if tds is None:
        errors.append('TDS is required')
    elif not isinstance(tds, (int, float)):
        errors.append('TDS must be a number')
    elif tds < 0:
        errors.append('TDS must be non-negative')
    
    if turbidity is None:
        errors.append('Turbidity is required')
    elif not isinstance(turbidity, (int, float)):
        errors.append('Turbidity must be a number')
    elif turbidity < 0:
        errors.append('Turbidity must be non-negative')
    
    return errors

def validate_thingspeak_credentials(channel_id, api_key):
    """Validate ThingSpeak credentials format"""
    errors = []
    
    if not channel_id:
        errors.append('Channel ID is required')
    elif not channel_id.isdigit():
        errors.append('Channel ID must contain only numbers')
    
    if not api_key:
        errors.append('API Key is required')
    elif not api_key.isalnum() or not all(c.isupper() or c.isdigit() for c in api_key):
        errors.append('API Key must contain only uppercase letters and numbers')
    
    return errors
