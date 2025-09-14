from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '<h1>Hello, Flask First!</h1><p>Welcome to your first Flask application running on Replit!</p>'

@app.route('/health')
def health_check():
    return {'status': 'healthy', 'message': 'Flask app is running'}

if __name__ == '__main__':
    # Configure for Replit environment
    # Bind to 0.0.0.0:5000 and allow all hosts for proxy compatibility
    app.run(host='0.0.0.0', port=5000, debug=True)