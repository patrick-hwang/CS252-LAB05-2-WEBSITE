# 🚀 Enhanced Geocoding Website - Setup Guide

## 📋 Project Overview

This project has been upgraded with:
- ✅ **FastAPI Backend** (replacing Flask)
- ✅ **Hugging Face AI Integration** (Sentiment Analysis, NER, Translation)
- ✅ **Tunnel Service Support** (ngrok, pinggy.io, Tailscale)
- ✅ **Enhanced React Frontend** with AI Features
- ✅ **Real-time Weather & Geocoding APIs**

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- Node.js 16+
- pip (Python package manager)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `fastapi` - Modern Python web framework
- `uvicorn` - ASGI server
- `transformers` - Hugging Face models
- `torch` - PyTorch for ML models
- `python-dotenv` - Environment variable management
- `pyngrok` - Ngrok integration

### Step 2: Install Node Dependencies

```bash
npm install
```

### Step 3: Configure Environment Variables

The `.env` file already contains basic configuration. Update as needed:

```env
# OpenWeather API Key (required for weather features)
OPENWEATHER_API_KEY=32d4a0376e3e5b25c76f44af2add84b7

# FastAPI Configuration
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000

# Tunnel Service (pinggy, ngrok, or none)
TUNNEL_SERVICE=pinggy
```

## 🚀 Running the Application

### Option 1: Local Development (No Tunnel)

**Terminal 1 - Start FastAPI Backend:**
```bash
python app.py
# or
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

API will be available at: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

**Terminal 2 - Start React Frontend:**
```bash
npm run start
```

Frontend will be available at: `http://localhost:3000`

### Option 2: With Tunnel (Public URL)

#### Using **pinggy.io** (Recommended - No Auth Required)

**Terminal 1 - Start FastAPI:**
```bash
python app.py
```

**Terminal 2 - Start Tunnel:**
```bash
./setup_tunnel.sh pinggy
```

You'll see a URL like: `https://xyz123.pinggy.io`
Use this URL in your frontend!

#### Using **ngrok** (Requires Auth Token)

1. Sign up at https://ngrok.com
2. Get your auth token from dashboard
3. Update `.env`:
   ```env
   NGROK_AUTH_TOKEN=your_token_here
   TUNNEL_SERVICE=ngrok
   ```

**Terminal 1 - Start FastAPI:**
```bash
python app.py
```

**Terminal 2 - Start Tunnel:**
```bash
./setup_tunnel.sh ngrok
```

#### Using **Tailscale** (Secure Mesh Network)

1. Install Tailscale: https://tailscale.com
2. Run:
   ```bash
   ./setup_tunnel.sh tailscale
   ```

## 📡 API Endpoints

All endpoints are available at: `http://localhost:8000` (or your tunnel URL)

### Geocoding & Location
- `GET /api/geocode?dest=Paris` - Geocode a location
- `GET /api/weather?lat=48.856&lon=2.295` - Get weather
- `GET /api/places?lat=48.856&lon=2.295` - Get nearby places

### AI Features (Hugging Face)
- `POST /api/sentiment?text=I love this!` - Sentiment analysis
- `POST /api/ner?text=John works at Google` - Named Entity Recognition
- `POST /api/translate?text=Hello&target_lang=es` - Translation

### Health Check
- `GET /health` - Health status
- `GET /docs` - Interactive API documentation (Swagger UI)

## 💻 Frontend Features

### New AI Components
1. **Sentiment Analysis** - Analyze emotional tone of text
2. **Named Entity Recognition** - Extract people, organizations, locations
3. **Translation** - Translate to 8+ languages

### Existing Features
- Interactive map with Leaflet.js
- Real-time weather display
- Location search and geocoding
- User authentication

## 🔧 Environment Variables for Different Scenarios

### Development (Local)
```env
VITE_API_URL=http://localhost:8000
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=8000
```

### Production with Tunnel
```env
VITE_API_URL=https://your-tunnel-url.pinggy.io
TUNNEL_SERVICE=pinggy
```

### With Ngrok
```env
VITE_API_URL=https://your-ngrok-url.ngrok.io
NGROK_AUTH_TOKEN=your_token
TUNNEL_SERVICE=ngrok
```

## 📊 Project Structure

```
/
├── app.py                      # FastAPI backend
├── setup_tunnel.sh             # Tunnel service setup script
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
├── vite.config.js              # Vite configuration
├── package.json                # Node dependencies
├── src/
│   ├── App.jsx                 # Main app component
│   ├── AIFeatures.jsx          # NEW: AI features component
│   ├── AIFeatures.css          # NEW: AI features styling
│   ├── Map.jsx                 # Map component
│   ├── components/
│   │   └── Login.jsx           # Login component
│   └── ...
└── public/                     # Static files
```

## 🤖 Hugging Face Models Used

1. **Sentiment Analysis**: `distilbert-base-uncased-finetuned-sst-2-english`
   - Models emotion/sentiment in English text
   - Fast and lightweight

2. **Named Entity Recognition**: `dslim/bert-base-multilingual-cased-ner`
   - Extracts entities (people, locations, organizations)
   - Supports multiple languages

3. **Translation**: Google Translate API (via googletrans)
   - Supports 100+ languages
   - Fast and reliable

## 🚨 Troubleshooting

### Port Already in Use
```bash
# Kill process using port 8000
lsof -ti:8000 | xargs kill -9

# Or use different port
python app.py --port 8001
```

### Hugging Face Model Download Issues
First run downloads models (~500MB). Ensure good internet connection.

```bash
# Clear cache if needed
rm -rf ~/.cache/huggingface/
```

### CORS Issues
Ensure backend is running and CORS is enabled (it is by default in app.py)

### Tunnel Not Working
1. Check internet connection
2. Ensure port 8000 is open
3. Try alternative tunnel service
4. Check firewall settings

## 📚 Additional Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **Hugging Face**: https://huggingface.co/
- **ngrok**: https://ngrok.com/
- **pinggy.io**: https://pinggy.io/
- **Tailscale**: https://tailscale.com/
- **React**: https://react.dev/
- **Vite**: https://vitejs.dev/

## 🎯 Next Steps

1. Deploy to production (Vercel, Heroku, AWS)
2. Add more Hugging Face models
3. Implement caching for better performance
4. Add user authentication/authorization
5. Set up CI/CD pipeline

## 📝 Notes

- Models are cached in memory for performance
- Translation uses Google Translate (no API key needed)
- Weather data requires OpenWeather API key
- Keep tunnel URLs secret in production

---

Happy coding! 🚀
