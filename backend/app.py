from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/api/check-content', methods=['POST'])
def check_content():
    return jsonify({
        "safe": True,
        "probability": 0.0,
        "message": "Content checking is disabled"
    }), 200

if __name__ == '__main__':
    app.run(port=5002)
