from flask import Flask, request, jsonify
from config import Config
import requests as http_client

app = Flask(__name__)

app.config.from_object(Config)

@app.route('/', methods=['GET'])
def home():
    return jsonify(
        {
            'message': 'Welcome to the Gateway API',
            'status': 'success',
            'version': '1.0.0'
        }
    )

@app.route('/health', methods=['GET'])
def health():
    return jsonify(
        {
            'message':'health',
            'status': 201
        }
    )

#test auth service
@app.route('/api/<path:endpoint>', methods=['GET','POST','PUT','DELETE'])
def auth_service(endpoint):
    #target_url =  "http://127.0.0.1:8001/"
    target_url =  f"{Config.AUTH_SERVICE_URL}/{endpoint}" 

    try:
        response = http_client.request(
            method=request.method,
            url=target_url,
            json=request.get_json(silent=True),  
            timeout=10                            
        )
           
        return jsonify(response.json()), response.status_code

    except http_client.exceptions.ConnectionError:
        # Auth service is down or not running
        return jsonify({
            'error': 'Auth service unavailable',
            'detail': f'Could not connect to auth service at {Config.AUTH_SERVICE_URL}'
        }), 503


if __name__ == '__main__':
    print(f"🚀 Gateway starting on {Config.HOST}:{Config.PORT}")
    print(f"📍 Environment: {Config.ENV}")
    print(f"🔍 Debug mode: {Config.DEBUG}")
    print(f"✅ Visit: http://{Config.HOST}:{Config.PORT}/")
    print(f"🔗 Auth Service: {Config.AUTH_SERVICE_URL}")


    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )