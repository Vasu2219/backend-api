"""
User management API endpoints
"""

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.services.auth_service import AuthService

users_bp = Blueprint('users', __name__)
auth_service = AuthService()

@users_bp.route('/profile', methods=['GET'])
@login_required
def get_profile():
    """Get current user profile"""
    try:
        return jsonify({
            'success': True,
            'data': {
                'id': current_user.id,
                'username': current_user.username,
                'email': current_user.email,
                'is_admin': current_user.is_admin,
                'preferred_language': current_user.preferred_language,
                'data_source': current_user.data_source,
                'thingspeak_channel_id': current_user.thingspeak_channel_id,
                'thingspeak_read_api_key': current_user.thingspeak_read_api_key,
                'blink_auth_token': current_user.blink_auth_token,
                'blink_device_id': current_user.blink_device_id,
                'email_verified': current_user.email_verified
            }
        })
    except Exception as e:
        print(f"Error in get_profile: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@users_bp.route('/profile', methods=['PUT'])
@login_required
def update_profile():
    """Update user profile"""
    try:
        data = request.get_json()
        
        # Update basic profile information
        if 'username' in data:
            current_user.username = data['username']
        if 'email' in data:
            current_user.email = data['email']
        if 'preferred_language' in data:
            current_user.preferred_language = data['preferred_language']
        
        current_user.save()
        
        return jsonify({
            'success': True,
            'message': 'Profile updated successfully'
        })
    except Exception as e:
        print(f"Error in update_profile: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@users_bp.route('/settings', methods=['GET'])
@login_required
def get_settings():
    """Get user settings"""
    try:
        settings_data = {
            'data_source': current_user.data_source,
            'thingspeak': {
                'channel_id': current_user.thingspeak_channel_id,
                'read_api_key': current_user.thingspeak_read_api_key
            },
            'blink': {
                'auth_token': current_user.blink_auth_token,
                'device_id': current_user.blink_device_id
            },
            'preferred_language': current_user.preferred_language
        }
        
        return jsonify({
            'success': True,
            'data': settings_data
        })
    except Exception as e:
        print(f"Error in get_settings: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@users_bp.route('/settings', methods=['PUT'])
@login_required
def update_settings():
    """Update user settings"""
    try:
        data = request.get_json()
        
        data_source = data.get('data_source')
        thingspeak_channel_id = data.get('thingspeak_channel_id')
        thingspeak_read_api_key = data.get('thingspeak_read_api_key')
        blink_auth_token = data.get('blink_auth_token')
        blink_device_id = data.get('blink_device_id')
        preferred_language = data.get('preferred_language')
        
        result = auth_service.update_user_settings(
            current_user,
            data_source,
            thingspeak_channel_id,
            thingspeak_read_api_key,
            blink_auth_token,
            blink_device_id,
            preferred_language
        )
        
        if result['success']:
            return jsonify(result)
        else:
            return jsonify(result), 400
            
    except Exception as e:
        print(f"Error in update_settings: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@users_bp.route('/change-language', methods=['POST'])
@login_required
def change_language():
    """Change user preferred language"""
    try:
        data = request.get_json()
        language = data.get('language')
        
        if language in ['en', 'te', 'ta']:
            current_user.preferred_language = language
            current_user.save()
            return jsonify({'success': True, 'message': 'Language updated successfully'})
        else:
            return jsonify({'success': False, 'message': 'Invalid language'}), 400
            
    except Exception as e:
        print(f"Error in change_language: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500
