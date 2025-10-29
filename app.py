
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import csv, math, os

app = Flask(__name__, static_folder='static', static_url_path='/')
CORS(app)

DATA_FILE = os.path.join(app.static_folder, 'sample_data.csv')
crops = []

def load_data():
    global crops
    crops = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for r in reader:
                soil_types = [s.strip() for s in r['soil_types'].split('|') if s.strip()]
                season = [s.strip() for s in r.get('season','').replace(';',',').split(',') if s.strip()]
                crops.append({
                    'name': r['name'],
                    'soil': soil_types,
                    'rain_min': float(r['rain_min']),
                    'rain_max': float(r['rain_max']),
                    'temp_min': float(r['temp_min']),
                    'temp_max': float(r['temp_max']),
                    'water_need': float(r['water_need_lph_season']),
                    'season': season
                })

def score_crop(crop, inputs):
    score = 0.0
    if inputs['soil'] in crop['soil']:
        score += 30.0
    rain_mid = (crop['rain_min'] + crop['rain_max'])/2.0
    rain_range = max(1.0, crop['rain_max'] - crop['rain_min'])
    rain_diff = abs(inputs['rainfall'] - rain_mid)
    score += max(0.0, 30.0 - (rain_diff / rain_range) * 30.0)
    temp_mid = (crop['temp_min'] + crop['temp_max'])/2.0
    temp_range = max(1.0, crop['temp_max'] - crop['temp_min'])
    temp_diff = abs(inputs['temperature'] - temp_mid)
    score += max(0.0, 20.0 - (temp_diff / temp_range) * 20.0)
    if inputs['water'] >= crop['water_need']:
        score += 20.0
    else:
        score += max(0.0, 20.0 * (inputs['water'] / crop['water_need']))
    if inputs['season'] in crop['season']:
        score += 10.0
    return round(score, 1)

def explain_crop(crop, inputs):
    parts = []
    parts.append("Soil: " + ( "suitable" if inputs['soil'] in crop['soil'] else "not ideal" ))
    parts.append(f"Rainfall preference: {int(crop['rain_min'])}-{int(crop['rain_max'])} mm")
    parts.append(f"Temperature preference: {int(crop['temp_min'])}-{int(crop['temp_max'])} °C")
    parts.append(f"Water need: {int(crop['water_need'])} liters/ha/day")
    return parts

@app.route('/api/recommend', methods=['POST'])
def recommend():
    payload = request.json
    inputs = {
        'soil': payload.get('soil','loamy'),
        'rainfall': float(payload.get('rainfall', 800)),
        'temperature': float(payload.get('temperature', 25)),
        'water': float(payload.get('water', 5000)),
        'season': payload.get('season', 'kharif')
    }
    top_n = int(payload.get('top_n', 4))
    scored = []
    for c in crops:
        s = score_crop(c, inputs)
        scored.append({
            'name': c['name'],
            'score': s,
            'season': c['season'],
            'explanation': explain_crop(c, inputs)
        })
    scored.sort(key=lambda x: x['score'], reverse=True)
    return jsonify({'results': scored[:top_n], 'all': scored})

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/sample_data.csv')
def sample_csv():
    return send_from_directory(app.static_folder, 'sample_data.csv', as_attachment=True)

if __name__ == '__main__':
    load_data()
    app.run(host='0.0.0.0', port=5000, debug=True)
