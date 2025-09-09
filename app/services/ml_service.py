"""
ML Service - maintaining all original functionality
"""

import joblib
import numpy as np
import os

class MLService:
    """Machine Learning Service with all original functionality"""
    
    def __init__(self):
        self.model = None
        self.scaler = None
        self.load_models()
    
    def load_models(self):
        """Load ML models (same as original)"""
        try:
            # Load the trained model and scaler
            model_path = os.path.join(os.path.dirname(__file__), '../../models/wqi_model.pkl')
            scaler_path = os.path.join(os.path.dirname(__file__), '../../models/scaler.pkl')
            
            if os.path.exists(model_path) and os.path.exists(scaler_path):
                self.model = joblib.load(model_path)
                self.scaler = joblib.load(scaler_path)
                print("ML models loaded successfully")
            else:
                print("ML model files not found, using formula-based calculation only")
        except Exception as e:
            print(f"Error loading ML models: {e}")
            self.model = None
            self.scaler = None
    
    def predict_wqi(self, ph, tds, turbidity):
        """Predict WQI using ML model (same as original)"""
        try:
            if self.model is not None and self.scaler is not None:
                # Prepare input data
                input_data = np.array([[ph, tds, turbidity]])
                input_scaled = self.scaler.transform(input_data)
                
                # Make prediction
                wqi_predicted = self.model.predict(input_scaled)[0]
                return wqi_predicted
            else:
                # Fallback to formula-based calculation
                from app.services.water_quality_service import WaterQualityService
                wq_service = WaterQualityService()
                return wq_service.calculate_wqi(ph, tds, turbidity)
        except Exception as e:
            print(f"Error in ML prediction: {e}")
            # Fallback to formula-based calculation
            from app.services.water_quality_service import WaterQualityService
            wq_service = WaterQualityService()
            return wq_service.calculate_wqi(ph, tds, turbidity)
    
    def get_feature_importance(self):
        """Get feature importance from the model"""
        try:
            if self.model is not None and hasattr(self.model, 'feature_importances_'):
                return {
                    'ph': float(self.model.feature_importances_[0]),
                    'tds': float(self.model.feature_importances_[1]),
                    'turbidity': float(self.model.feature_importances_[2])
                }
            return None
        except Exception as e:
            print(f"Error getting feature importance: {e}")
            return None
