"""
Authentication Service - maintaining all original functionality
"""

import re
from datetime import datetime
from app.models.user import User
from app.services.email_service import EmailService

class AuthService:
    """Authentication Service with all original functionality"""
    
    def __init__(self):
        self.email_service = EmailService()
    
    def is_valid_email(self, email):
        """Validate email format (same as original)"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    def register_user(self, username, email, password, preferred_language='en'):
        """Register new user (same as original)"""
        try:
            # Validate email format
            if not self.is_valid_email(email):
                return {'success': False, 'message': 'Invalid email format. Please enter a valid email address.'}

            # Check if email already exists
            if User.find_by_email(email):
                return {'success': False, 'message': 'Email already registered'}

            # Generate verification token
            verification_token = self.email_service.generate_verification_token()
            
            # Create user
            user = User.create_user(
                username=username,
                email=email,
                password=password,
                preferred_language=preferred_language,
                verification_token=verification_token
            )
            
            # Send welcome email
            try:
                self.email_service.send_welcome_email(user)
                return {'success': True, 'message': 'Registration successful! Please check your email to verify your account.', 'user': user}
            except Exception as email_error:
                print(f"Email sending failed: {str(email_error)}")
                return {'success': True, 'message': 'Registration successful! However, email verification could not be sent. Please contact support.', 'user': user}
                
        except Exception as e:
            print(f"Registration error: {str(e)}")
            return {'success': False, 'message': 'An error occurred during registration. Please try again.'}
    
    def login_user(self, username, password):
        """Login user (same as original)"""
        try:
            if not username or not password:
                return {'success': False, 'message': 'Please provide both username and password'}
            
            # Try to find user by username first, then by email if username not found
            user = User.find_by_username(username)
            
            # If not found by username, try to find by email (in case user entered email as username)
            if not user:
                user = User.find_by_email(username)
            
            if user and user.check_password(password):
                # Check if this is the admin user
                if username == 'admin' or user.username == 'admin':
                    user.is_admin = True
                    user.save()
                
                return {'success': True, 'message': 'Login successful', 'user': user}
            
            return {'success': False, 'message': 'Invalid username/email or password'}
        except Exception as e:
            print(f"Login error: {str(e)}")
            return {'success': False, 'message': 'An error occurred during login. Please try again.'}
    
    def verify_email(self, token):
        """Verify email with token (same as original)"""
        try:
            from app import mongo
            from bson import ObjectId
            
            user_data = mongo.db.users.find_one({'verification_token': token})
            if user_data:
                user = User(user_data)
                user.email_verified = True
                user.verification_token = None
                user.save()
                return {'success': True, 'message': 'Email verified successfully!'}
            else:
                return {'success': False, 'message': 'Invalid verification token'}
        except Exception as e:
            print(f"Email verification error: {str(e)}")
            return {'success': False, 'message': 'An error occurred during email verification.'}
    
    def change_password(self, user, current_password, new_password, confirm_password):
        """Change user password (same as original)"""
        try:
            if not current_password or not new_password or not confirm_password:
                return {'success': False, 'message': 'Please fill in all password fields'}
            
            if new_password != confirm_password:
                return {'success': False, 'message': 'New passwords do not match'}
            
            if not user.check_password(current_password):
                return {'success': False, 'message': 'Current password is incorrect'}
            
            user.set_password(new_password)
            return {'success': True, 'message': 'Password updated successfully'}
            
        except Exception as e:
            print(f"Password change error: {str(e)}")
            return {'success': False, 'message': f'An error occurred: {str(e)}'}
    
    def update_user_settings(self, user, data_source, thingspeak_channel_id=None, thingspeak_read_api_key=None, 
                           blink_auth_token=None, blink_device_id=None, preferred_language=None):
        """Update user settings (same as original)"""
        try:
            if data_source not in ['thingspeak', 'blink']:
                return {'success': False, 'message': 'Invalid data source selected.'}

            user.data_source = data_source

            if data_source == 'thingspeak':
                if not thingspeak_channel_id or not thingspeak_read_api_key:
                    return {'success': False, 'message': 'ThingSpeak Channel ID and Read API Key are required.'}

                user.thingspeak_channel_id = thingspeak_channel_id
                user.thingspeak_read_api_key = thingspeak_read_api_key

            else:  # Blink
                if not blink_auth_token or not blink_device_id:
                    return {'success': False, 'message': 'Blink Authentication Token and Device ID are required.'}

                user.blink_auth_token = blink_auth_token
                user.blink_device_id = blink_device_id

            if preferred_language:
                user.preferred_language = preferred_language

            user.save()
            return {'success': True, 'message': 'Settings updated successfully!'}

        except Exception as e:
            print(f"Error updating settings: {str(e)}")
            return {'success': False, 'message': 'An error occurred while updating settings.'}
