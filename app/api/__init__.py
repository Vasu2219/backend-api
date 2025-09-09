"""
API controllers for the Water Quality Monitoring System
"""

from .auth import auth_bp
from .water_quality import water_quality_bp
from .admin import admin_bp
from .users import users_bp

__all__ = ['auth_bp', 'water_quality_bp', 'admin_bp', 'users_bp']
