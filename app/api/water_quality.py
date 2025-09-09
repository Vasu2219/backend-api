"""
Water Quality API endpoints
"""

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.services.water_quality_service import WaterQualityService
from app.services.email_service import EmailService

water_quality_bp = Blueprint('water_quality', __name__)
water_quality_service = WaterQualityService()
email_service = EmailService()

@water_quality_bp.route('/latest', methods=['GET'])
@login_required
def get_latest_data():
    """Get latest water quality data"""
    try:
        # Get user's preferred language
        user_lang = current_user.preferred_language if current_user else 'en'
        
        # Get latest data
        data = water_quality_service.get_latest_data(current_user)
        if not data:
            return jsonify({'success': False, 'message': 'Failed to fetch data from ThingSpeak'}), 500

        # Generate interpretations with translations
        interpretation = {
            "ph": email_service.get_ph_interpretation(data['ph'], user_lang),
            "tds": email_service.get_tds_interpretation(data['tds'], user_lang),
            "turbidity": email_service.get_turbidity_interpretation(data['turbidity'], user_lang),
            "overall": email_service.get_overall_interpretation(data['wqi_formula'], user_lang)
        }

        # Prepare response data
        response_data = {
            'success': True,
            'data': {
                'ph': data['ph'],
                'tds': data['tds'],
                'turbidity': data['turbidity'],
                'wqi_formula': data['wqi_formula'],
                'wqi_predicted': data['wqi_predicted'],
                'plot_image': data['plot_image'],
                'timestamp': data['timestamp'],
                'interpretation': interpretation
            }
        }

        return jsonify(response_data)
    except Exception as e:
        print(f"Error in get_latest_data: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@water_quality_bp.route('/predict', methods=['POST'])
@login_required
def predict_water_quality():
    """Predict water quality from input parameters"""
    try:
        data = request.get_json()
        ph = float(data.get('ph'))
        tds = float(data.get('tds'))
        turbidity = float(data.get('turbidity'))

        # Calculate WQI
        wqi_formula = water_quality_service.calculate_wqi(ph, tds, turbidity)
        wqi_predicted = water_quality_service.ml_service.predict_wqi(ph, tds, turbidity)

        # Create visualization
        plot_image = water_quality_service.create_visualization(ph, tds, turbidity, wqi_formula, wqi_predicted)

        # Get user's preferred language
        user_lang = current_user.preferred_language if current_user else 'en'

        # Generate interpretations
        interpretation = {
            "ph": email_service.get_ph_interpretation(ph, user_lang),
            "tds": email_service.get_tds_interpretation(tds, user_lang),
            "turbidity": email_service.get_turbidity_interpretation(turbidity, user_lang),
            "overall": email_service.get_overall_interpretation(wqi_formula, user_lang)
        }

        return jsonify({
            'success': True,
            'data': {
                'ph': ph,
                'tds': tds,
                'turbidity': turbidity,
                'wqi_formula': wqi_formula,
                'wqi_predicted': wqi_predicted,
                'plot_image': plot_image,
                'interpretation': interpretation
            }
        })
    except Exception as e:
        print(f"Error in predict_water_quality: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@water_quality_bp.route('/visualization', methods=['POST'])
@login_required
def create_visualization():
    """Create water quality visualization"""
    try:
        data = request.get_json()
        ph = float(data.get('ph'))
        tds = float(data.get('tds'))
        turbidity = float(data.get('turbidity'))
        wqi_formula = float(data.get('wqi_formula', 0))
        wqi_predicted = float(data.get('wqi_predicted', 0))

        plot_image = water_quality_service.create_visualization(ph, tds, turbidity, wqi_formula, wqi_predicted)

        return jsonify({
            'success': True,
            'plot_image': plot_image
        })
    except Exception as e:
        print(f"Error in create_visualization: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500

@water_quality_bp.route('/generate-report', methods=['POST'])
@login_required
def generate_report():
    """Generate and send water quality report via email"""
    try:
        data = request.get_json()
        
        # Get user's email from the current user
        user_email = current_user.email
        if not user_email:
            return jsonify({'success': False, 'message': 'User email not found'}), 400

        # Send water quality report
        email_service.send_water_quality_report(current_user, data)
        
        return jsonify({'success': True, 'message': 'Report sent successfully'})
        
    except Exception as e:
        print(f"Error sending report: {str(e)}")
        return jsonify({'success': False, 'message': str(e)}), 500

@water_quality_bp.route('/history', methods=['GET'])
@login_required
def get_history():
    """Get water quality history for user"""
    try:
        from app.models.water_quality_data import WaterQualityData
        
        limit = request.args.get('limit', 100, type=int)
        data_list = WaterQualityData.find_by_user(current_user.id, limit)
        
        history = []
        for data in data_list:
            history.append({
                'id': data.id,
                'ph': data.ph,
                'tds': data.tds,
                'turbidity': data.turbidity,
                'wqi_formula': data.wqi_formula,
                'wqi_predicted': data.wqi_predicted,
                'timestamp': data.timestamp.isoformat() if data.timestamp else None,
                'data_source': data.data_source
            })
        
        return jsonify({
            'success': True,
            'data': history
        })
    except Exception as e:
        print(f"Error in get_history: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500
