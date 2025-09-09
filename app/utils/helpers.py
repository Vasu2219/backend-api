"""
Helper utility functions
"""

import re
import secrets
import string
from datetime import datetime

def is_valid_email(email):
    """Validate email format (same as original)"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def generate_verification_token():
    """Generate verification token (same as original)"""
    return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32))

def format_timestamp(timestamp):
    """Format timestamp for display"""
    if isinstance(timestamp, str):
        try:
            timestamp = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        except:
            return timestamp
    
    if timestamp:
        return timestamp.strftime('%Y-%m-%d %H:%M:%S')
    return None

def validate_water_quality_parameters(ph, tds, turbidity):
    """Validate water quality parameters"""
    errors = []
    
    if not isinstance(ph, (int, float)) or ph < 0 or ph > 14:
        errors.append("pH must be a number between 0 and 14")
    
    if not isinstance(tds, (int, float)) or tds < 0:
        errors.append("TDS must be a positive number")
    
    if not isinstance(turbidity, (int, float)) or turbidity < 0:
        errors.append("Turbidity must be a positive number")
    
    return errors

def get_wqi_grade(wqi):
    """Get WQI grade (same as original)"""
    if wqi >= 80:
        return 'A'
    elif wqi >= 60:
        return 'B'
    else:
        return 'C'

def sanitize_input(data):
    """Sanitize input data"""
    if isinstance(data, str):
        return data.strip()
    elif isinstance(data, dict):
        return {key: sanitize_input(value) for key, value in data.items()}
    elif isinstance(data, list):
        return [sanitize_input(item) for item in data]
    return data

def format_error_message(error):
    """Format error message for API response"""
    if isinstance(error, Exception):
        return str(error)
    return str(error)
