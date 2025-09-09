"""
User model - maintaining all original functionality
"""

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from bson import ObjectId
from datetime import datetime, timedelta
from app import mongo

class User(UserMixin):
    """User model with all original functionality"""
    
    def __init__(self, user_data):
        self.id = str(user_data.get('_id'))
        self.username = user_data.get('username')
        self.password = user_data.get('password')
        self.is_admin = user_data.get('is_admin', False)
        self.data_source = user_data.get('data_source', 'thingspeak')
        self.thingspeak_channel_id = user_data.get('thingspeak_channel_id')
        self.thingspeak_read_api_key = user_data.get('thingspeak_read_api_key')
        self.blink_auth_token = user_data.get('blink_auth_token')
        self.blink_device_id = user_data.get('blink_device_id')
        self.password_reset_attempts = user_data.get('password_reset_attempts', 0)
        self.last_password_reset = user_data.get('last_password_reset')
        self.email = user_data.get('email')
        self.preferred_language = user_data.get('preferred_language', 'en')
        self.verification_token = user_data.get('verification_token')
        self.email_verified = user_data.get('email_verified', False)
        self._user_data = user_data
    
    def __repr__(self):
        return f'<User {self.username}>'
    
    def set_password(self, password):
        """Set password with hashing"""
        self.password = generate_password_hash(password)
        self.save()
    
    def check_password(self, password):
        """Check password against hash"""
        return check_password_hash(self.password, password)
    
    def increment_reset_attempts(self):
        """Increment password reset attempts (same as original)"""
        if self.password_reset_attempts is None:
            self.password_reset_attempts = 0
        self.password_reset_attempts += 1
        self.last_password_reset = datetime.utcnow()
        self.save()
    
    def reset_password_attempts(self):
        """Reset password reset attempts"""
        self.password_reset_attempts = 0
        self.last_password_reset = None
        self.save()
    
    def is_password_reset_locked(self):
        """Check if password reset is locked (same as original)"""
        if not self.last_password_reset or self.password_reset_attempts is None:
            return False
        # Lock for 15 minutes if 5 failed attempts
        if self.password_reset_attempts >= 5:
            lockout_duration = timedelta(minutes=15)
            if datetime.utcnow() - self.last_password_reset < lockout_duration:
                return True
            else:
                # Reset attempts if lockout period has passed
                self.reset_password_attempts()
                return False
        return False
    
    def save(self):
        """Save user to database"""
        user_data = {
            'username': self.username,
            'password': self.password,
            'is_admin': self.is_admin,
            'data_source': self.data_source,
            'thingspeak_channel_id': self.thingspeak_channel_id,
            'thingspeak_read_api_key': self.thingspeak_read_api_key,
            'blink_auth_token': self.blink_auth_token,
            'blink_device_id': self.blink_device_id,
            'password_reset_attempts': self.password_reset_attempts,
            'last_password_reset': self.last_password_reset,
            'email': self.email,
            'preferred_language': self.preferred_language,
            'verification_token': self.verification_token,
            'email_verified': self.email_verified
        }
        
        if self.id:
            # Update existing user
            mongo.db.users.update_one(
                {'_id': ObjectId(self.id)},
                {'$set': user_data}
            )
        else:
            # Create new user
            result = mongo.db.users.insert_one(user_data)
            self.id = str(result.inserted_id)
    
    @staticmethod
    def find_by_id(user_id):
        """Find user by ID"""
        user_data = mongo.db.users.find_one({'_id': ObjectId(user_id)})
        return User(user_data) if user_data else None
    
    @staticmethod
    def find_by_username(username):
        """Find user by username"""
        user_data = mongo.db.users.find_one({'username': username})
        return User(user_data) if user_data else None
    
    @staticmethod
    def find_by_email(email):
        """Find user by email"""
        user_data = mongo.db.users.find_one({'email': email})
        return User(user_data) if user_data else None
    
    @staticmethod
    def find_all_by_username(username):
        """Find all users with username (for admin purposes)"""
        users_data = mongo.db.users.find({'username': username})
        return [User(user_data) for user_data in users_data]
    
    @staticmethod
    def create_user(username, email, password, is_admin=False, **kwargs):
        """Create new user (same as original)"""
        user_data = {
            'username': username,
            'email': email,
            'password': generate_password_hash(password),
            'is_admin': is_admin,
            'data_source': kwargs.get('data_source', 'thingspeak'),
            'thingspeak_channel_id': kwargs.get('thingspeak_channel_id'),
            'thingspeak_read_api_key': kwargs.get('thingspeak_read_api_key'),
            'blink_auth_token': kwargs.get('blink_auth_token'),
            'blink_device_id': kwargs.get('blink_device_id'),
            'password_reset_attempts': 0,
            'last_password_reset': None,
            'preferred_language': kwargs.get('preferred_language', 'en'),
            'verification_token': kwargs.get('verification_token'),
            'email_verified': kwargs.get('email_verified', False)
        }
        result = mongo.db.users.insert_one(user_data)
        user_data['_id'] = result.inserted_id
        return User(user_data)
