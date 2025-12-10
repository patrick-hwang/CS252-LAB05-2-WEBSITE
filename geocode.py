from flask import Flask, request, jsonify
import requests
from googletrans import Translator
from flask_cors import CORS
import time

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

API_KEY = '32d4a0376e3e5b25c76f44af2add84b7'  # OpenWeatherMap API key
translator = Translator()
last_nominatim_call = 0

@app.route('/geocode', methods=['GET'])
def geocode():
    global last_nominatim_call
    dest = request.args.get('dest')
    if not dest:
        return jsonify({'error': 'No destination provided'}), 400
    
    try:
        # Nominatim requires minimum 1 second between requests
        time_since_last = time.time() - last_nominatim_call
        if time_since_last < 1:
            time.sleep(1 - time_since_last)
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        resp = requests.get(
            'https://nominatim.openstreetmap.org/search',
            params={'format': 'json', 'q': dest},
            headers=headers,
            timeout=10
        )
        last_nominatim_call = time.time()
        
        if resp.status_code != 200:
            return jsonify({'error': f'Nominatim error {resp.status_code}'}), resp.status_code
        data = resp.json()
        if data:
            lat = data[0].get('lat')
            lon = data[0].get('lon')
            if lat and lon:
                return jsonify({'lat': lat, 'lon': lon})
            return jsonify({'error': 'Invalid response format'}), 502
        else:
            return jsonify({'error': 'No results found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/weather', methods=['GET'])
def weather():
    lat = request.args.get('lat')
    lon = request.args.get('lon')
    if not lat or not lon:
        return jsonify({'error': 'Latitude and longitude required'}), 400
    
    try:
        response = requests.get(f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric')
        data = response.json()
        if data.get('cod') == 200:
            weather_data = {
                'temp': data['main']['temp'],
                'description': data['weather'][0]['description'],
                'icon': data['weather'][0]['icon'],
                'city': data['name']
            }
            return jsonify(weather_data)
        else:
            return jsonify({'error': data.get('message', 'Weather API error')}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/places', methods=['GET'])
def places():
    lat = request.args.get('lat')
    lng = request.args.get('lng')
    if not lat or not lng:
        return jsonify({'error': 'Latitude and longitude required'}), 400
    
    query = f'[out:json]; (node(around:5000,{lat},{lng})["tourism"="hotel"]; node(around:5000,{lat},{lng})["amenity"="restaurant"]; node(around:5000,{lat},{lng})["amenity"="cafe"]; node(around:5000,{lat},{lng})["leisure"="park"]; node(around:5000,{lat},{lng})["amenity"="place_of_worship"]; ); out;'
    try:
        resp = requests.get(
            'https://overpass-api.de/api/interpreter',
            params={'data': query},
            timeout=20
        )
        if resp.status_code != 200:
            return jsonify({'error': f'Overpass error {resp.status_code}'}), resp.status_code
        data = resp.json()
        elements = data.get('elements', [])
        hotels = [e for e in elements if e.get('tags', {}).get('tourism') == 'hotel'][:1]
        restaurants = [e for e in elements if e.get('tags', {}).get('amenity') == 'restaurant'][:1]
        cafes = [e for e in elements if e.get('tags', {}).get('amenity') == 'cafe'][:1]
        parks = [e for e in elements if e.get('tags', {}).get('leisure') == 'park'][:1]
        worships = [e for e in elements if e.get('tags', {}).get('amenity') == 'place_of_worship'][:1]
        all_places = hotels + restaurants + cafes + parks + worships
        places_data = [{
            'id': p['id'],
            'lat': p['lat'],
            'lon': p['lon'],
            'type': p.get('tags', {}).get('tourism') or p.get('tags', {}).get('amenity') or p.get('tags', {}).get('leisure') or 'place_of_worship',
            'name': p.get('tags', {}).get('name') or 'Unnamed'
        } for p in all_places]
        return jsonify(places_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/translate', methods=['GET'])
def translate():
    text = request.args.get('text')
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    try:
        translated = translator.translate(text, src='en', dest='vi')
        return jsonify({'translated': translated.text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)