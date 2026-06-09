from flask import Flask, send_from_directory, request, jsonify
import os
import json
from datetime import datetime

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESPONSES_FILE = os.path.join(BASE_DIR, 'responses.json')

# ── Helper ──────────────────────────────────────────────
def load_responses():
    if not os.path.exists(RESPONSES_FILE):
        return []
    with open(RESPONSES_FILE, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except:
            return []

def save_responses(data):
    with open(RESPONSES_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ── Pages ────────────────────────────────────────────────
@app.route('/')
def home():
    return send_from_directory(BASE_DIR, 'index.html')

@app.route('/response.html')
def response():
    return send_from_directory(BASE_DIR, 'response.html')

@app.route('/view-responses')
def view_responses():
    return send_from_directory(BASE_DIR, 'view_responses.html')

# ── Assets ───────────────────────────────────────────────
@app.route('/images/<path:filename>')
def images(filename):
    return send_from_directory(os.path.join(BASE_DIR, 'images'), filename)

@app.route('/music/<path:filename>')
def music(filename):
    return send_from_directory(os.path.join(BASE_DIR, 'music'), filename)

# ── API: Save Response ───────────────────────────────────
@app.route('/api/save-response', methods=['POST'])
def save_response():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data'}), 400

    entry = {
        'id': datetime.now().strftime('%Y%m%d_%H%M%S'),
        'timestamp': datetime.now().strftime('%d %b %Y, %I:%M %p'),
        'mood': data.get('mood', ''),
        'message': data.get('message', ''),
        'signature': data.get('signature', ''),
        'stickers': data.get('stickers', []),
    }

    responses = load_responses()
    responses.append(entry)
    save_responses(responses)

    return jsonify({'success': True, 'id': entry['id']})

# ── API: Get Responses ───────────────────────────────────
@app.route('/api/get-responses', methods=['GET'])
def get_responses():
    return jsonify(load_responses())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)