import os
from dotenv import load_dotenv

load_dotenv

class Config:
    HOST = os.getenv('HOST', '127.0.0.1')
    PORT = int(os.getenv('GATEWAY_PORT', 8000))
    ENV = os.getenv('ENV', 'development')
    DEBUG = ENV == 'development'

    #test learn
    AUTH_SERVICE_URL = os.getenv('AUTH_SERVICE_URL', 'http://127.0.0.1:8001')