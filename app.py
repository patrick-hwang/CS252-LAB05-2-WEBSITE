from fastapi import FastAPI, Query, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import requests
import os
from dotenv import load_dotenv
import time
from deep_translator import GoogleTranslator
import logging

# Hugging Face Models
import unicodedata

def remove_accents(text):
    """Remove Vietnamese accents by converting to NFD and filtering out diacritics"""
    nfd = unicodedata.normalize('NFD', text)
    return ''.join([c for c in nfd if not unicodedata.combining(c)])
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Enhanced Geocoding API", version="2.0")

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Environment Variables
API_KEY = os.getenv('OPENWEATHER_API_KEY', '32d4a0376e3e5b25c76f44af2add84b7')
HF_API_KEY = os.getenv('HF_API_KEY', '')

# Initialize rate limiting
last_nominatim_call = 0

# Hugging Face Models Cache
hf_models = {
    'sentiment': None,
    'ner': None,
    'summarizer': None,
}

# Pydantic Models
class GeocodingRequest(BaseModel):
    destination: str

class WeatherResponse(BaseModel):
    temp: float
    feels_like: float
    humidity: int
    description: str
    icon: str

class PlaceResponse(BaseModel):
    name: str
    lat: float
    lon: float
    address: str

class SentimentAnalysisResponse(BaseModel):
    text: str
    label: str
    score: float

class TranslationResponse(BaseModel):
    original: str
    translated: str
    source_lang: str
    target_lang: str

# Hugging Face Model Loaders
def load_sentiment_model():
    """Load sentiment analysis model on demand"""
    global hf_models
    if hf_models['sentiment'] is None:
        logger.info("Loading Hugging Face sentiment analysis model...")
        hf_models['sentiment'] = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )
    return hf_models['sentiment']

def load_ner_model():
    """Load Named Entity Recognition model on demand"""
    global hf_models
    if hf_models['ner'] is None:
        logger.info("Loading Hugging Face NER model...")
        hf_models['ner'] = pipeline("ner", model="dslim/bert-base-multilingual-cased-ner")
    return hf_models['ner']

def load_summarizer():
    """Load summarization model on demand"""
    global hf_models
    if hf_models['summarizer'] is None:
        logger.info("Loading Hugging Face summarizer model...")
        hf_models['summarizer'] = pipeline("summarization", model="facebook/bart-large-cnn")
    return hf_models['summarizer']

# Geocoding Endpoints
@app.get("/api/geocode")
async def geocode(dest: str = Query(..., description="Destination to geocode")):
    """Geocode a destination using Nominatim OpenStreetMap"""
    global last_nominatim_call
    
    if not dest:
        raise HTTPException(status_code=400, detail="No destination provided")
    
    try:
        # Nominatim rate limiting: minimum 1 second between requests
        time_since_last = time.time() - last_nominatim_call
        if time_since_last < 1:
            time.sleep(1 - time_since_last)
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        # Remove Vietnamese accents if present
        search_query = remove_accents(dest)
        resp = requests.get(
            'https://nominatim.openstreetmap.org/search',
            params={'format': 'json', 'q': search_query},
            headers=headers,
            timeout=10
        )
        last_nominatim_call = time.time()
        
        if resp.status_code != 200:
            raise HTTPException(
                status_code=resp.status_code,
                detail=f'Nominatim error {resp.status_code}'
            )
        
        data = resp.json()
        if data:
            lat = data[0].get('lat')
            lon = data[0].get('lon')
            if lat and lon:
                return {'lat': float(lat), 'lon': float(lon)}
            raise HTTPException(status_code=502, detail='Invalid response format')
        else:
            raise HTTPException(status_code=404, detail='No results found')
    
    except requests.exceptions.RequestException as e:
        logger.error(f"Geocoding error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Weather Endpoints
@app.get("/api/weather", response_model=Optional[WeatherResponse])
async def get_weather(
    lat: float = Query(..., description="Latitude"),
    lon: float = Query(..., description="Longitude")
):
    """Fetch weather data for given coordinates"""
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather"
        params = {
            'lat': lat,
            'lon': lon,
            'appid': API_KEY,
            'units': 'metric'
        }
        
        response = requests.get(url, params=params, timeout=10)
        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail=f'OpenWeather API error: {response.status_code}'
            )
        
        data = response.json()
        return {
            'temp': data['main']['temp'],
            'feels_like': data['main']['feels_like'],
            'humidity': data['main']['humidity'],
            'description': data['weather'][0]['description'],
            'icon': data['weather'][0]['icon']
        }
    
    except Exception as e:
        logger.error(f"Weather error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Places Endpoints (Nearby POIs)
@app.get("/api/places", response_model=List[dict])
async def get_nearby_places(
    lat: float = Query(..., description="Latitude"),
    lng: float = Query(..., description="Longitude")
):
    """Fetch nearby points of interest using Nominatim"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        # Using Nominatim reverse geocoding to get nearby places
        resp = requests.get(
            'https://nominatim.openstreetmap.org/reverse',
            params={'format': 'json', 'lat': lat, 'lon': lng, 'zoom': 18, 'addressdetails': 1},
            headers=headers,
            timeout=10
        )
        
        if resp.status_code != 200:
            raise HTTPException(
                status_code=resp.status_code,
                detail='Places API error'
            )
        
        data = resp.json()
        places = []
        
        # Extract address components as places
        if 'address' in data:
            address = data['address']
            for key, value in address.items():
                if key not in ['country_code']:
                    places.append({
                        'name': value,
                        'type': key,
                        'lat': lat,
                        'lon': lng
                    })
        
        return places[:10]  # Return top 10 places
    
    except Exception as e:
        logger.error(f"Places error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Hugging Face NLP Endpoints
@app.post("/api/sentiment", response_model=SentimentAnalysisResponse)
async def analyze_sentiment(text: str = Query(..., min_length=1)):
    """Analyze sentiment of text using Hugging Face model"""
    try:
        sentiment_pipeline = load_sentiment_model()
        result = sentiment_pipeline(text[:512])[0]  # Limit to 512 chars for model
        
        return {
            'text': text,
            'label': result['label'],
            'score': float(result['score'])
        }
    except Exception as e:
        logger.error(f"Sentiment analysis error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/ner")
async def named_entity_recognition(text: str = Query(..., min_length=1)):
    """Extract named entities from text"""
    try:
        ner_pipeline = load_ner_model()
        entities = ner_pipeline(text[:512])
        
        # Group entities by type
        grouped = {}
        for entity in entities:
            ent_type = entity['entity_group']
            if ent_type not in grouped:
                grouped[ent_type] = []
            grouped[ent_type].append(entity['word'])
        
        return {
            'text': text,
            'entities': grouped,
            'raw_entities': entities
        }
    except Exception as e:
        logger.error(f"NER error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/translate", response_model=TranslationResponse)
async def translate_text(
    text: str = Query(..., min_length=1),
    target_lang: str = Query('en', description="Target language code"),
    source_lang: str = Query('auto', description="Source language code (auto-detect)"),
):
    """Translate text using Google Translate"""
    try:
        # Use deep-translator which is more reliable
        translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text)
        
        return {
            'original': text,
            'translated': translated,
            'source_lang': source_lang,
            'target_lang': target_lang
        }
    except Exception as e:
        logger.error(f"Translation error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Health Check
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        'status': 'healthy',
        'service': 'Enhanced Geocoding & NLP API',
        'version': '2.0'
    }

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        'name': 'Enhanced Geocoding & NLP API',
        'version': '2.0',
        'description': 'FastAPI backend with Hugging Face integration',
        'endpoints': {
            'geocoding': '/api/geocode',
            'weather': '/api/weather',
            'places': '/api/places',
            'sentiment': '/api/sentiment',
            'ner': '/api/ner',
            'translate': '/api/translate',
            'health': '/health',
            'docs': '/docs'
        }
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv('FASTAPI_PORT', 5001))
    uvicorn.run(app, host="0.0.0.0", port=port)
