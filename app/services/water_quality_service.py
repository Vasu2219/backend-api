"""
Water Quality Service - maintaining all original functionality
"""

import numpy as np
import joblib
import requests
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import base64
from io import BytesIO
from datetime import datetime
from app.models.wqi_config import WQIConfig
from app.models.water_quality_data import WaterQualityData
from app.services.ml_service import MLService

class WaterQualityService:
    """Water Quality Service with all original functionality"""
    
    def __init__(self):
        self.ml_service = MLService()
    
    def get_current_config(self):
        """Get current WQI configuration (same as original)"""
        configs = WQIConfig.find_all()
        config_dict = {}
        for config in configs:
            config_dict[config.parameter] = {
                'min_value': config.min_value,
                'max_value': config.max_value,
                'weight': config.weight
            }
        return config_dict
    
    def calculate_wqi(self, ph, tds, turbidity):
        """Calculate WQI using original formula"""
        configs = self.get_current_config()
        
        # Calculate individual parameter scores with dynamic ranges
        def get_ph_score(ph):
            if ph < configs['ph_acidic']['min_value'] or ph > configs['ph_alkaline']['max_value']:
                return 0
            elif configs['ph_normal']['min_value'] <= ph <= configs['ph_normal']['max_value']:
                return 100
            else:
                return 80

        def get_tds_score(tds):
            if tds > configs['tds_high']['max_value']:
                return 0
            elif tds <= configs['tds_normal']['max_value']:
                return 100
            else:
                return 80 - ((tds - configs['tds_normal']['max_value']) * 0.1)

        def get_turbidity_score(turbidity):
            if turbidity > configs['turbidity_high']['max_value']:
                return 0
            elif turbidity <= configs['turbidity_normal']['max_value']:
                return 100
            else:
                return 80 - ((turbidity - configs['turbidity_normal']['max_value']) * 20)

        # Calculate scores
        ph_score = get_ph_score(ph)
        tds_score = get_tds_score(tds)
        turbidity_score = get_turbidity_score(turbidity)

        # Determine weights based on conditions using dynamic config
        if ph < configs['ph_acidic']['min_value'] or ph > configs['ph_alkaline']['max_value']:
            weights = {
                'ph': configs['ph_acidic']['weight'],
                'tds': configs['tds_normal']['weight'],
                'turbidity': configs['turbidity_normal']['weight']
            }
        elif tds > configs['tds_high']['max_value']:
            weights = {
                'ph': configs['ph_normal']['weight'],
                'tds': configs['tds_high']['weight'],
                'turbidity': configs['turbidity_normal']['weight']
            }
        elif turbidity > configs['turbidity_high']['max_value']:
            weights = {
                'ph': configs['ph_normal']['weight'],
                'tds': configs['tds_normal']['weight'],
                'turbidity': configs['turbidity_high']['weight']
            }
        else:
            weights = {
                'ph': configs['ph_normal']['weight'],
                'tds': configs['tds_normal']['weight'],
                'turbidity': configs['turbidity_normal']['weight']
            }

        # Calculate WQI
        wqi = (
            ph_score * weights['ph'] +
            tds_score * weights['tds'] +
            turbidity_score * weights['turbidity']
        )

        return wqi
    
    def get_wqi_grade(self, wqi):
        """Get WQI grade (same as original)"""
        if wqi >= 80:
            return 'A'
        elif wqi >= 60:
            return 'B'
        else:
            return 'C'
    
    def fetch_thingspeak_data(self, user):
        """Fetch data from ThingSpeak (same as original)"""
        try:
            from flask import current_app
            
            # Use user's ThingSpeak credentials if available, otherwise use defaults
            channel_id = user.thingspeak_channel_id or current_app.config['THINGSPEAK_CHANNEL_ID']
            read_api_key = user.thingspeak_read_api_key or current_app.config['THINGSPEAK_READ_API_KEY']
            
            print(f"Fetching data for user {user.username}")
            print(f"Using Channel ID: {channel_id}")
            print(f"Using API Key: {read_api_key}")
            
            if not channel_id or not read_api_key:
                print("No ThingSpeak credentials found")
                return None
                
            url = f"https://api.thingspeak.com/channels/{channel_id}/feeds/last.json"
            print(f"Fetching data from ThingSpeak URL: {url}")
            
            # Add timeout to prevent hanging requests
            response = requests.get(url, params={'api_key': read_api_key}, timeout=10)
            print(f"ThingSpeak API response status: {response.status_code}")
            print(f"ThingSpeak API response text: {response.text}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"Received ThingSpeak data: {data}")
                
                # Validate data fields
                if not all(key in data for key in ['field1', 'field2', 'field3']):
                    print("Missing required fields in ThingSpeak data")
                    return None
                    
                try:
                    return {
                        'ph': float(data['field1']),
                        'tds': float(data['field2']),
                        'turbidity': float(data['field3']),
                        'timestamp': data['created_at']
                    }
                except (ValueError, TypeError) as e:
                    print(f"Error converting ThingSpeak data: {e}")
                    return None
            else:
                print(f"ThingSpeak API error: {response.status_code} - {response.text}")
                return None
        except requests.Timeout:
            print("ThingSpeak API request timed out")
            return None
        except requests.RequestException as e:
            print(f"ThingSpeak API request error: {e}")
            return None
        except (KeyError, ValueError) as e:
            print(f"Error parsing ThingSpeak data: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error fetching ThingSpeak data: {e}")
            return None
    
    def create_visualization(self, ph, tds, turbidity, wqi_formula, wqi_predicted):
        """Create visualization (same as original)"""
        try:
            # Create figure with a light background
            plt.clf()  # Clear any existing plots
            fig = plt.figure(figsize=(12, 8), facecolor='white')
            
            # Create subplots with adjusted layout
            gs = plt.GridSpec(2, 2, figure=fig)
            
            # Parameter values plot
            ax1 = fig.add_subplot(gs[0, 0])
            params = ['pH', 'TDS (mg/L)', 'Turbidity (NTU)']
            values = [ph, tds, turbidity]
            colors = ['#17a2b8', '#28a745', '#ffc107']
            
            bars = ax1.bar(params, values, color=colors)
            ax1.set_title('Current Parameter Values', pad=15, fontsize=12, fontweight='bold')
            ax1.set_ylim(0, max(values) * 1.2)
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:.2f}', ha='center', va='bottom')
            
            # WQI Comparison
            ax2 = fig.add_subplot(gs[0, 1])
            wqi_values = [wqi_formula, wqi_predicted]
            wqi_labels = ['Formula WQI', 'ML Model WQI']
            
            bars = ax2.bar(wqi_labels, wqi_values, color=['#007bff', '#6f42c1'])
            ax2.set_title('WQI Comparison', pad=15, fontsize=12, fontweight='bold')
            ax2.set_ylim(0, 100)
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                ax2.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:.2f}', ha='center', va='bottom')
            
            # Parameter ranges plot
            ax3 = fig.add_subplot(gs[1, :])
            
            # Define ideal ranges with colors
            ranges = {
                'pH': {'range': (6.5, 8.5), 'optimal': (7.0, 8.0)},
                'TDS (mg/L)': {'range': (0, 1000), 'optimal': (0, 500)},
                'Turbidity (NTU)': {'range': (0, 5), 'optimal': (0, 1)}
            }
            
            current_values = {
                'pH': ph,
                'TDS (mg/L)': tds,
                'Turbidity (NTU)': turbidity
            }
            
            y_pos = np.arange(len(ranges))
            
            # Plot ranges with optimal zones
            for i, (param, range_data) in enumerate(ranges.items()):
                # Plot acceptable range
                full_range = range_data['range']
                ax3.barh(i, full_range[1] - full_range[0], left=full_range[0], 
                        color='#e9ecef', height=0.3, alpha=0.5)
                
                # Plot optimal range
                optimal = range_data['optimal']
                ax3.barh(i, optimal[1] - optimal[0], left=optimal[0],
                        color='#28a745', height=0.3, alpha=0.3)
                
                # Plot current value with color based on range
                current_val = current_values[param]
                color = '#28a745' if optimal[0] <= current_val <= optimal[1] else (
                    '#ffc107' if full_range[0] <= current_val <= full_range[1] else '#dc3545')
                ax3.plot(current_val, i, 'o', color=color, markersize=10)
                
                # Add value label
                ax3.text(current_val, i, f' {current_val:.2f}', 
                        va='center', ha='left' if current_val < full_range[1]/2 else 'right')
            
            ax3.set_yticks(y_pos)
            ax3.set_yticklabels(ranges.keys())
            ax3.set_title('Parameter Ranges Analysis', pad=15, fontsize=12, fontweight='bold')
            
            # Add legend for range plot
            from matplotlib.patches import Patch
            legend_elements = [
                Patch(facecolor='#28a745', alpha=0.3, label='Optimal Range'),
                Patch(facecolor='#e9ecef', alpha=0.5, label='Acceptable Range'),
                plt.Line2D([0], [0], marker='o', color='#28a745', label='Good',
                          markerfacecolor='#28a745', markersize=8, linestyle=''),
                plt.Line2D([0], [0], marker='o', color='#ffc107', label='Acceptable',
                          markerfacecolor='#ffc107', markersize=8, linestyle=''),
                plt.Line2D([0], [0], marker='o', color='#dc3545', label='Poor',
                          markerfacecolor='#dc3545', markersize=8, linestyle='')
            ]
            ax3.legend(handles=legend_elements, loc='center left', bbox_to_anchor=(1, 0.5))
            
            # Adjust layout
            plt.tight_layout()
            
            # Convert plot to base64 string
            buffer = BytesIO()
            fig.savefig(buffer, format='png', dpi=300, bbox_inches='tight')
            buffer.seek(0)
            image_png = buffer.getvalue()
            buffer.close()
            plt.close(fig)  # Explicitly close the figure
            
            return base64.b64encode(image_png).decode('utf-8')
        except Exception as e:
            print(f"Error creating visualization: {e}")
            return None
    
    def get_latest_data(self, user):
        """Get latest water quality data for user"""
        try:
            # Fetch data from ThingSpeak
            thingspeak_data = self.fetch_thingspeak_data(user)
            if not thingspeak_data:
                return None

            # Extract values
            ph = float(thingspeak_data['ph'])
            tds = float(thingspeak_data['tds'])
            turbidity = float(thingspeak_data['turbidity'])

            # Calculate WQI
            wqi_formula = self.calculate_wqi(ph, tds, turbidity)
            wqi_predicted = self.ml_service.predict_wqi(ph, tds, turbidity)

            # Create visualization
            plot_image = self.create_visualization(ph, tds, turbidity, wqi_formula, wqi_predicted)

            # Save data to database
            WaterQualityData.create_data(
                user_id=user.id,
                ph=ph,
                tds=tds,
                turbidity=turbidity,
                wqi_formula=wqi_formula,
                wqi_predicted=wqi_predicted
            )

            return {
                'ph': ph,
                'tds': tds,
                'turbidity': turbidity,
                'wqi_formula': wqi_formula,
                'wqi_predicted': wqi_predicted,
                'plot_image': plot_image,
                'timestamp': thingspeak_data['timestamp']
            }
        except Exception as e:
            print(f"Error in get_latest_data: {e}")
            return None
