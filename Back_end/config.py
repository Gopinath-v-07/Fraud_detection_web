"""
Configuration for Fraud Detection Flask API
"""

import os


class Config:
    """Base configuration"""
    
    # Server settings
    HOST = os.environ.get('FLASK_HOST', '0.0.0.0')
    PORT = int(os.environ.get('FLASK_PORT', 5000))
    DEBUG = os.environ.get('FLASK_ENV', 'development') == 'development'
    
    # Model path
    MODEL_PATH = os.environ.get(
        'MODEL_PATH',
        os.path.dirname(os.path.abspath(__file__))
    )
    
    # Flask settings
    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = True if DEBUG else False


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    HOST = '0.0.0.0'


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
