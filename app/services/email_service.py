"""
Email Service - maintaining all original functionality
"""

import re
import secrets
import string
from flask import current_app
from flask_mail import Message
from app import mail

class EmailService:
    """Email Service with all original functionality"""
    
    def __init__(self):
        pass
    
    def is_valid_email(self, email):
        """Validate email format (same as original)"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    def generate_verification_token(self):
        """Generate verification token (same as original)"""
        return ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(32))
    
    def send_welcome_email(self, user):
        """Send welcome email (same as original)"""
        try:
            print(f"\nPreparing welcome email for user: {user.username}")
            print(f"User email: {user.email}")
            print(f"Verification token: {user.verification_token}")

            msg = Message(
                "Welcome to KARE Water Quality Analysis System",
                recipients=[user.email],
                sender=current_app.config['MAIL_DEFAULT_SENDER']
            )

            # Create HTML content (same as original)
            html_content = f"""
            <html>
            <head>
                <style>
                    body {{ font-family: Arial, sans-serif; line-height: 1.6; }}
                    .container {{ max-width: 800px; margin: 0 auto; padding: 20px; }}
                    .header {{ color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }}
                    .content {{ margin: 20px 0; }}
                    .button {{ 
                        display: inline-block;
                        padding: 10px 20px;
                        background-color: #3498db;
                        color: white;
                        text-decoration: none;
                        border-radius: 5px;
                        margin: 20px 0;
                    }}
                    .footer {{ margin-top: 20px; font-size: 0.9em; color: #666; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <h2 class="header">Welcome to KARE Water Quality Analysis System!</h2>
                    
                    <div class="content">
                        <p>Dear {user.username},</p>
                        
                        <p>Thank you for registering with KARE's Real-Time Water Quality Analysis System!</p>
                        
                        <h3>Our Team:</h3>
                        <ul>
                            <li>G Vasu (Team Lead)</li>
                            <li>Pavan Kumar (Data Analyst)</li>
                            <li>Charan (Backend Developer)</li>
                            <li>Sai Kiran (Frontend Developer)</li>
                            <li>Tharun (IoT Specialist)</li>
                        </ul>
                        
                        <h3>Key Features:</h3>
                        <ol>
                            <li>Real-time Water Quality Monitoring</li>
                            <li>Multi-language Support (English, Telugu, Tamil)</li>
                            <li>Detailed Water Quality Reports</li>
                            <li>Statistical Analysis and Visualizations</li>
                            <li>Customizable Alert System</li>
                            <li>Historical Data Analysis</li>
                            <li>Mobile Responsive Dashboard</li>
                        </ol>
                        
                        <p>To complete your registration, please verify your email by clicking the button below:</p>
                        
                        <a href="{current_app.config.get('FRONTEND_URL', 'http://localhost:3000')}/verify-email/{user.verification_token}" class="button">
                            Verify Email Address
                        </a>
                        
                        <p>If the button doesn't work, you can copy and paste this link into your browser:</p>
                        <p>{current_app.config.get('FRONTEND_URL', 'http://localhost:3000')}/verify-email/{user.verification_token}</p>
                    </div>
                    
                    <div class="footer">
                        <p>This is an automated message, please do not reply to this email.</p>
                        <p>If you did not register for this service, please ignore this email.</p>
                    </div>
                </div>
            </body>
            </html>
            """

            msg.html = html_content
            mail.send(msg)
            print("Welcome email sent successfully!")
            return True

        except Exception as e:
            print(f"Error sending welcome email: {str(e)}")
            print(f"Error type: {type(e).__name__}")
            raise e
    
    def send_water_quality_report(self, user, data):
        """Send water quality report (same as original)"""
        try:
            print("\nPreparing to send water quality report:")
            print(f"User: {user.username}")
            print(f"Email: {user.email}")
            print(f"Language: {user.preferred_language}")

            # Validate email format
            if not self.is_valid_email(user.email):
                raise ValueError("Invalid email format. Please provide a valid email address.")

            # Generate analysis based on water quality parameters
            analysis = f"""
            Water Quality Analysis Report:
            
            1. Overall Assessment:
            The water quality analysis shows the following parameters:
            - pH Level: {data['ph']} ({self.get_ph_interpretation(data['ph'], user.preferred_language)['message']})
            - TDS Level: {data['tds']} mg/L ({self.get_tds_interpretation(data['tds'], user.preferred_language)['message']})
            - Turbidity: {data['turbidity']} NTU ({self.get_turbidity_interpretation(data['turbidity'], user.preferred_language)['message']})
            - Water Quality Index: {data['wqi']} ({self.get_overall_interpretation(data['wqi'], user.preferred_language)['message']})
            """
            
            # Get interpretations in user's preferred language
            ph_interpretation = self.get_ph_interpretation(data['ph'], user.preferred_language)
            tds_interpretation = self.get_tds_interpretation(data['tds'], user.preferred_language)
            turbidity_interpretation = self.get_turbidity_interpretation(data['turbidity'], user.preferred_language)
            overall_interpretation = self.get_overall_interpretation(data['wqi'], user.preferred_language)
            
            # Create visualization
            print("Creating visualization...")
            from app.services.water_quality_service import WaterQualityService
            wq_service = WaterQualityService()
            plot_image_data = wq_service.create_visualization(data['ph'], data['tds'], data['turbidity'], data['wqi'], data['wqi'])
            
            print("Preparing email message...")
            msg = Message(
                subject='Water Quality Analysis Report',
                recipients=[user.email],
                sender=current_app.config['MAIL_DEFAULT_SENDER']
            )
            
            # Create HTML content (same as original)
            html_content = f"""
            <html>
                <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                    <h2 style="color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px;">
                        Water Quality Analysis Report
                    </h2>
                    
                    <p>Dear {user.username},</p>
                    
                    <h3 style="color: #2c3e50;">Current Parameters:</h3>
                    <ul>
                        <li>pH: {data['ph']}</li>
                        <li>TDS: {data['tds']} mg/L</li>
                        <li>Turbidity: {data['turbidity']} NTU</li>
                        <li>Water Quality Index (WQI): {data['wqi']}</li>
                    </ul>
                    
                    <div style="margin: 20px 0;">
                        <h4 style="color: #3498db;">Analysis Results</h4>
                        <p>{analysis}</p>
                    </div>
                    
                    <div style="margin: 20px 0;">
                        <h4 style="color: #3498db;">Recommendations</h4>
                        <p>{overall_interpretation['suggestions']}</p>
                    </div>
                    
                    <div style="margin: 20px 0;">
                        <h4 style="color: #3498db;">Precautions</h4>
                        <p>{overall_interpretation['precautions']}</p>
                    </div>
                    
                    <h3 style="color: #2c3e50;">Visualization:</h3>
                    <img src="cid:plot" alt="Water Quality Visualization" style="max-width: 100%;">
                    
                    <p style="margin-top: 20px; font-size: 0.9em; color: #666;">
                        Report Generated On: {data.get('timestamp', 'N/A')}
                    </p>
                    
                    <p style="margin-top: 20px;">
                        Best regards,<br>
                        KARE Water Quality Analysis Team
                    </p>
                </body>
            </html>
            """
            
            msg.html = html_content
            
            # Attach the plot image
            if plot_image_data:
                print("Attaching visualization to email...")
                import base64
                plot_image_bytes = base64.b64decode(plot_image_data)
                msg.attach("plot.png", "image/png", plot_image_bytes, 'inline', headers=[['Content-ID', '<plot>']])
            
            print("Sending email...")
            mail.send(msg)
            print("Email sent successfully!")
            
            return True
            
        except Exception as e:
            print(f"Error sending report: {str(e)}")
            print(f"Error details: {type(e).__name__}")
            raise e
    
    def get_ph_interpretation(self, ph, language='en'):
        """Get pH interpretation (same as original)"""
        if 7.0 <= ph <= 8.0:
            message = "pH is in the optimal range for drinking water."
            suggestions = "No action required. Continue regular monitoring."
            precautions = "Maintain current water treatment practices."
        elif 6.5 <= ph <= 8.5:
            message = "pH is acceptable but not optimal for drinking water."
            suggestions = "Consider adjusting water treatment to bring pH closer to neutral."
            precautions = "Monitor pH levels more frequently."
        elif ph < 6.5:
            message = "Water is too acidic and may be corrosive. Not recommended for drinking."
            suggestions = "Add alkaline substances to neutralize acidity. Consider installing a pH correction system."
            precautions = "Avoid using acidic water for cooking or drinking. Check for corrosion in pipes."
        else:
            message = "Water is too alkaline and may taste bitter. Not recommended for drinking."
            suggestions = "Add acid neutralizers or install a pH correction system."
            precautions = "Avoid using alkaline water for cooking or drinking. Check for scale buildup in pipes."
        
        return {
            "grade": "A" if 7.0 <= ph <= 8.0 else "B" if 6.5 <= ph <= 8.5 else "C",
            "message": message,
            "suggestions": suggestions,
            "precautions": precautions
        }
    
    def get_tds_interpretation(self, tds, language='en'):
        """Get TDS interpretation (same as original)"""
        if tds <= 300:
            message = "TDS level is excellent, indicating very pure water."
            suggestions = "No action required. Continue regular monitoring."
            precautions = "Maintain current water treatment practices."
        elif tds <= 500:
            message = "TDS level is acceptable for drinking water but monitoring is recommended."
            suggestions = "Consider installing a reverse osmosis system if TDS continues to rise."
            precautions = "Monitor TDS levels regularly. Check for potential contamination sources."
        else:
            message = "TDS level is too high. Water may taste unpleasant and contain harmful minerals."
            suggestions = "Install a reverse osmosis system or water softener. Consider alternative water sources."
            precautions = "Avoid drinking water with high TDS. Check for potential industrial contamination."
        
        return {
            "grade": "A" if tds <= 300 else "B" if tds <= 500 else "C",
            "message": message,
            "suggestions": suggestions,
            "precautions": precautions
        }
    
    def get_turbidity_interpretation(self, turbidity, language='en'):
        """Get turbidity interpretation (same as original)"""
        if turbidity <= 1:
            message = "Water is very clear with excellent turbidity levels."
            suggestions = "No action required. Continue regular monitoring."
            precautions = "Maintain current water treatment practices."
        elif turbidity <= 5:
            message = "Turbidity is acceptable but water clarity could be improved."
            suggestions = "Consider installing or upgrading filtration systems."
            precautions = "Monitor turbidity levels regularly. Check for potential contamination sources."
        else:
            message = "Water is too cloudy and requires treatment before consumption."
            suggestions = "Install or upgrade filtration systems. Consider using coagulation treatment."
            precautions = "Do not drink cloudy water. Boil water before use. Check for potential contamination sources."
        
        return {
            "grade": "A" if turbidity <= 1 else "B" if turbidity <= 5 else "C",
            "message": message,
            "suggestions": suggestions,
            "precautions": precautions
        }
    
    def get_overall_interpretation(self, wqi, language='en'):
        """Get overall interpretation (same as original)"""
        if wqi >= 80:
            message = "Water quality is excellent and safe for drinking."
            suggestions = "Continue current water treatment practices. Regular monitoring is sufficient."
            precautions = "Maintain existing water treatment systems. Regular testing is recommended."
        elif wqi >= 60:
            message = "Water quality is acceptable but regular monitoring is recommended."
            suggestions = "Consider upgrading water treatment systems. Implement regular testing schedule."
            precautions = "Monitor water quality parameters more frequently. Check treatment systems regularly."
        else:
            message = "Water quality is poor. Treatment is required before consumption."
            suggestions = "Immediate action required. Install comprehensive water treatment system. Consider alternative water sources."
            precautions = "Do not consume untreated water. Boil water before use. Regular testing is essential."
        
        return {
            "grade": "A" if wqi >= 80 else "B" if wqi >= 60 else "C",
            "message": message,
            "suggestions": suggestions,
            "precautions": precautions
        }
