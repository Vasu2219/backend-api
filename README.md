# Water Quality Monitoring System - Backend

A Flask-based REST API backend for real-time water quality monitoring and analysis using IoT sensors and machine learning.

## Features

- **RESTful API**: Clean API endpoints for all functionality
- **Authentication**: JWT-based authentication with Flask-Login
- **Water Quality Analysis**: Real-time monitoring with ML predictions
- **Email Reports**: Automated email reporting system
- **Admin Dashboard**: User and system management
- **Multi-language Support**: English, Telugu, Tamil
- **IoT Integration**: ThingSpeak and Blink platform support
- **MongoDB**: Scalable NoSQL database

## Project Structure

```
backend/
├── app/
│   ├── __init__.py              # Flask app factory
│   ├── api/                     # API controllers
│   │   ├── auth.py             # Authentication endpoints
│   │   ├── water_quality.py    # Water quality endpoints
│   │   ├── admin.py            # Admin endpoints
│   │   └── users.py            # User management endpoints
│   ├── models/                  # Database models
│   │   ├── user.py             # User model
│   │   ├── wqi_config.py       # WQI configuration model
│   │   └── water_quality_data.py # Water quality data model
│   ├── services/                # Business logic services
│   │   ├── auth_service.py     # Authentication service
│   │   ├── water_quality_service.py # Water quality service
│   │   ├── email_service.py    # Email service
│   │   └── ml_service.py       # Machine learning service
│   ├── middleware/              # Middleware
│   │   ├── error_handler.py    # Error handling
│   │   └── auth_middleware.py  # Authentication middleware
│   └── utils/                   # Utility functions
│       ├── helpers.py          # Helper functions
│       └── validators.py       # Validation functions
├── models/                      # ML model files
│   ├── wqi_model.pkl          # Trained Random Forest model
│   ├── scaler.pkl             # Feature scaler
│   └── label_encoder.pkl      # Label encoder
├── run.py                      # Application entry point
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp env_example.txt .env
   # Edit .env with your configuration
   ```

5. **Run the application**:
   ```bash
   python run.py
   ```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user
- `GET /api/auth/verify-email/<token>` - Verify email
- `POST /api/auth/change-password` - Change password
- `GET /api/auth/me` - Get current user

### Water Quality
- `GET /api/water-quality/latest` - Get latest water quality data
- `POST /api/water-quality/predict` - Predict water quality
- `POST /api/water-quality/visualization` - Create visualization
- `POST /api/water-quality/generate-report` - Generate email report
- `GET /api/water-quality/history` - Get historical data

### Admin
- `GET /api/admin/users` - Get all users
- `DELETE /api/admin/users/<id>` - Delete user
- `GET /api/admin/wqi-config` - Get WQI configurations
- `PUT /api/admin/wqi-config/<id>` - Update WQI configuration
- `GET /api/admin/system-stats` - Get system statistics

### Users
- `GET /api/users/profile` - Get user profile
- `PUT /api/users/profile` - Update user profile
- `GET /api/users/settings` - Get user settings
- `PUT /api/users/settings` - Update user settings
- `POST /api/users/change-language` - Change language

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Flask secret key | `your_secret_key` |
| `MONGODB_URI` | MongoDB connection string | `mongodb://localhost:27017/water_quality_db` |
| `MAIL_USERNAME` | Email username | - |
| `MAIL_PASSWORD` | Email password | - |
| `THINGSPEAK_CHANNEL_ID` | ThingSpeak channel ID | - |
| `THINGSPEAK_READ_API_KEY` | ThingSpeak API key | - |
| `CORS_ORIGINS` | Allowed CORS origins | `http://localhost:3000` |

### Database Setup

The application uses MongoDB. Make sure MongoDB is running and accessible at the configured URI.

### ML Models

Place the trained ML models in the `models/` directory:
- `wqi_model.pkl` - Random Forest model
- `scaler.pkl` - Feature scaler
- `label_encoder.pkl` - Label encoder

## Development

### Running in Development Mode

```bash
export FLASK_ENV=development
python run.py
```

### Running with Gunicorn (Production)

```bash
gunicorn -c gunicorn.conf.py run:app
```

## API Usage Examples

### Register User
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "password123",
    "language": "en"
  }'
```

### Login User
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "password123"
  }'
```

### Get Latest Water Quality Data
```bash
curl -X GET http://localhost:5000/api/water-quality/latest \
  -H "Authorization: Bearer <token>"
```

## Features Maintained from Original

- ✅ All original water quality calculation logic
- ✅ ThingSpeak IoT integration
- ✅ Email reporting system
- ✅ Multi-language support
- ✅ Admin dashboard functionality
- ✅ User management
- ✅ WQI configuration management
- ✅ Machine learning predictions
- ✅ Data visualization
- ✅ Authentication and authorization

## Team

- **G Vasu** (Team Lead)
- **Pavan Kumar** (Data Analyst)
- **Charan** (Backend Developer)
- **Sai Kiran** (Frontend Developer)
- **Tharun** (IoT Specialist)

## License

This project is part of a capstone project for KL University.
