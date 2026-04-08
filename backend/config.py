import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    DEBUG = False
    TESTING = False
    
class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///fashion_search.db')
    MODEL_PATH = os.getenv('MODEL_PATH', './models')
    UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', './uploads')
    
class ProductionConfig(Config):
    """Production configuration"""
    DATABASE_URL = os.getenv('DATABASE_URL')
    MODEL_PATH = os.getenv('MODEL_PATH')
    UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER')
