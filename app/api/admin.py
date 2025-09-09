"""
Admin API endpoints
"""

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from bson import ObjectId
from app.models.user import User
from app.models.wqi_config import WQIConfig

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/users', methods=['GET'])
@login_required
def get_users():
    """Get all users (admin only)"""
    try:
        # Ensure user is admin
        if not current_user.is_admin:
            return jsonify({'success': False, 'message': 'Access denied. Admin privileges required.'}), 403
        
        # Get all users except current admin
        from app import mongo
        users_data = mongo.db.users.find({'_id': {'$ne': ObjectId(current_user.id)}})
        users = []
        
        for user_data in users_data:
            users.append({
                'id': str(user_data['_id']),
                'username': user_data['username'],
                'email': user_data['email'],
                'is_admin': user_data.get('is_admin', False),
                'email_verified': user_data.get('email_verified', False),
                'preferred_language': user_data.get('preferred_language', 'en'),
                'created_at': user_data.get('created_at')
            })
        
        return jsonify({
            'success': True,
            'data': users
        })
    except Exception as e:
        print(f"Error in get_users: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@admin_bp.route('/users/<user_id>', methods=['DELETE'])
@login_required
def delete_user(user_id):
    """Delete user (admin only)"""
    try:
        # Ensure user is admin
        if not current_user.is_admin:
            return jsonify({'success': False, 'message': 'Access denied. Admin privileges required.'}), 403
        
        # Check if trying to delete own account
        if user_id == current_user.id:
            return jsonify({'success': False, 'message': 'Cannot delete your own account'}), 400
        
        # Find and delete user
        from app import mongo
        user_data = mongo.db.users.find_one({'_id': ObjectId(user_id)})
        if not user_data:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        mongo.db.users.delete_one({'_id': ObjectId(user_id)})
        return jsonify({'success': True, 'message': 'User deleted successfully'})
        
    except Exception as e:
        print(f"Error in delete_user: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@admin_bp.route('/wqi-config', methods=['GET'])
@login_required
def get_wqi_config():
    """Get WQI configurations (admin only)"""
    try:
        # Ensure user is admin
        if not current_user.is_admin:
            return jsonify({'success': False, 'message': 'Access denied. Admin privileges required.'}), 403
        
        configs = WQIConfig.find_all()
        config_data = []
        
        for config in configs:
            config_data.append({
                'id': config.id,
                'parameter': config.parameter,
                'min_value': config.min_value,
                'max_value': config.max_value,
                'weight': config.weight,
                'updated_at': config.updated_at.isoformat() if config.updated_at else None,
                'updated_by': config.updated_by
            })
        
        return jsonify({
            'success': True,
            'data': config_data
        })
    except Exception as e:
        print(f"Error in get_wqi_config: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@admin_bp.route('/wqi-config/<config_id>', methods=['PUT'])
@login_required
def update_wqi_config(config_id):
    """Update WQI configuration (admin only)"""
    try:
        # Ensure user is admin
        if not current_user.is_admin:
            return jsonify({'success': False, 'message': 'Access denied. Admin privileges required.'}), 403
        
        data = request.get_json()
        min_value = data.get('min_value')
        max_value = data.get('max_value')
        weight = data.get('weight')
        
        if None in [min_value, max_value, weight]:
            return jsonify({'success': False, 'message': 'Invalid parameters'}), 400
        
        # Find and update config
        from app import mongo
        config_data = mongo.db.wqi_config.find_one({'_id': ObjectId(config_id)})
        if not config_data:
            return jsonify({'success': False, 'message': 'Configuration not found'}), 404
        
        config = WQIConfig(config_data)
        config.min_value = min_value
        config.max_value = max_value
        config.weight = weight
        config.updated_by = current_user.id
        config.save()
        
        return jsonify({'success': True, 'message': 'Configuration updated successfully'})
        
    except Exception as e:
        print(f"Error in update_wqi_config: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@admin_bp.route('/system-stats', methods=['GET'])
@login_required
def get_system_stats():
    """Get system statistics (admin only)"""
    try:
        # Ensure user is admin
        if not current_user.is_admin:
            return jsonify({'success': False, 'message': 'Access denied. Admin privileges required.'}), 403
        
        from app import mongo
        
        # Get user count
        total_users = mongo.db.users.count_documents({})
        admin_users = mongo.db.users.count_documents({'is_admin': True})
        regular_users = total_users - admin_users
        
        # Get water quality data count
        total_readings = mongo.db.water_quality_data.count_documents({})
        
        # Get recent activity (last 24 hours)
        from datetime import datetime, timedelta
        yesterday = datetime.utcnow() - timedelta(days=1)
        recent_readings = mongo.db.water_quality_data.count_documents({
            'timestamp': {'$gte': yesterday}
        })
        
        stats = {
            'total_users': total_users,
            'admin_users': admin_users,
            'regular_users': regular_users,
            'total_readings': total_readings,
            'recent_readings': recent_readings
        }
        
        return jsonify({
            'success': True,
            'data': stats
        })
    except Exception as e:
        print(f"Error in get_system_stats: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500
