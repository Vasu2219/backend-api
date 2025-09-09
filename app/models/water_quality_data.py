"""
Water Quality Data model for storing historical data
"""

from bson import ObjectId
from datetime import datetime
from app import mongo

class WaterQualityData:
    """Water Quality Data model for storing sensor readings"""
    
    def __init__(self, data):
        self.id = str(data.get('_id'))
        self.user_id = data.get('user_id')
        self.ph = data.get('ph')
        self.tds = data.get('tds')
        self.turbidity = data.get('turbidity')
        self.wqi_formula = data.get('wqi_formula')
        self.wqi_predicted = data.get('wqi_predicted')
        self.timestamp = data.get('timestamp', datetime.utcnow())
        self.data_source = data.get('data_source', 'thingspeak')
        self._data = data
    
    def __repr__(self):
        return f'<WaterQualityData {self.timestamp}>'
    
    def save(self):
        """Save water quality data to database"""
        data = {
            'user_id': self.user_id,
            'ph': self.ph,
            'tds': self.tds,
            'turbidity': self.turbidity,
            'wqi_formula': self.wqi_formula,
            'wqi_predicted': self.wqi_predicted,
            'timestamp': self.timestamp,
            'data_source': self.data_source
        }
        
        if self.id:
            # Update existing data
            mongo.db.water_quality_data.update_one(
                {'_id': ObjectId(self.id)},
                {'$set': data}
            )
        else:
            # Create new data
            result = mongo.db.water_quality_data.insert_one(data)
            self.id = str(result.inserted_id)
    
    @staticmethod
    def create_data(user_id, ph, tds, turbidity, wqi_formula, wqi_predicted, data_source='thingspeak'):
        """Create new water quality data entry"""
        data = {
            'user_id': user_id,
            'ph': ph,
            'tds': tds,
            'turbidity': turbidity,
            'wqi_formula': wqi_formula,
            'wqi_predicted': wqi_predicted,
            'timestamp': datetime.utcnow(),
            'data_source': data_source
        }
        result = mongo.db.water_quality_data.insert_one(data)
        data['_id'] = result.inserted_id
        return WaterQualityData(data)
    
    @staticmethod
    def find_by_user(user_id, limit=100):
        """Find water quality data by user ID"""
        data_list = mongo.db.water_quality_data.find(
            {'user_id': user_id}
        ).sort('timestamp', -1).limit(limit)
        return [WaterQualityData(data) for data in data_list]
    
    @staticmethod
    def find_latest_by_user(user_id):
        """Find latest water quality data by user ID"""
        data = mongo.db.water_quality_data.find_one(
            {'user_id': user_id},
            sort=[('timestamp', -1)]
        )
        return WaterQualityData(data) if data else None
