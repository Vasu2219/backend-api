"""
Database models for the Water Quality Monitoring System
"""

from .user import User
from .wqi_config import WQIConfig
from .water_quality_data import WaterQualityData

__all__ = ['User', 'WQIConfig', 'WaterQualityData']
