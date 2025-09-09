"""
WQI Configuration model - maintaining all original functionality
"""

from bson import ObjectId
from datetime import datetime
from app import mongo

class WQIConfig:
    """WQI Configuration model with all original functionality"""
    
    def __init__(self, config_data):
        self.id = str(config_data.get('_id'))
        self.parameter = config_data.get('parameter')
        self.min_value = config_data.get('min_value')
        self.max_value = config_data.get('max_value')
        self.weight = config_data.get('weight')
        self.updated_at = config_data.get('updated_at', datetime.utcnow())
        self.updated_by = config_data.get('updated_by')
        self._config_data = config_data
    
    def __repr__(self):
        return f'<WQIConfig {self.parameter}>'
    
    def save(self):
        """Save configuration to database"""
        config_data = {
            'parameter': self.parameter,
            'min_value': self.min_value,
            'max_value': self.max_value,
            'weight': self.weight,
            'updated_at': self.updated_at,
            'updated_by': self.updated_by
        }
        
        if self.id:
            # Update existing config
            mongo.db.wqi_config.update_one(
                {'_id': ObjectId(self.id)},
                {'$set': config_data}
            )
        else:
            # Create new config
            result = mongo.db.wqi_config.insert_one(config_data)
            self.id = str(result.inserted_id)
    
    @staticmethod
    def find_by_parameter(parameter):
        """Find configuration by parameter"""
        config_data = mongo.db.wqi_config.find_one({'parameter': parameter})
        return WQIConfig(config_data) if config_data else None
    
    @staticmethod
    def find_all():
        """Find all configurations"""
        configs = mongo.db.wqi_config.find()
        return [WQIConfig(config_data) for config_data in configs]
    
    @staticmethod
    def create_config(parameter, min_value, max_value, weight, updated_by=None):
        """Create new configuration (same as original)"""
        config_data = {
            'parameter': parameter,
            'min_value': min_value,
            'max_value': max_value,
            'weight': weight,
            'updated_at': datetime.utcnow(),
            'updated_by': updated_by
        }
        result = mongo.db.wqi_config.insert_one(config_data)
        config_data['_id'] = result.inserted_id
        return WQIConfig(config_data)
    
    @staticmethod
    def initialize_default_configs():
        """Initialize default configurations (same as original)"""
        if not WQIConfig.find_all():
            default_configs = [
                ('ph_normal', 7.0, 8.0, 0.4),
                ('ph_acidic', 6.5, 7.0, 0.5),
                ('ph_alkaline', 8.0, 8.5, 0.5),
                ('tds_normal', 0, 500, 0.3),
                ('tds_high', 500, 1000, 0.4),
                ('turbidity_normal', 0, 1, 0.3),
                ('turbidity_high', 1, 5, 0.4)
            ]
            for parameter, min_value, max_value, weight in default_configs:
                WQIConfig.create_config(parameter, min_value, max_value, weight)
