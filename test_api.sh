#!/bin/bash

# API Test Script - Test tất cả endpoints
# Ensure backend is running trước: python app.py

API_URL="${1:-http://localhost:8000}"

echo "🧪 Testing Enhanced Geocoding API"
echo "=================================="
echo "API URL: $API_URL"
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

# Function to test endpoint
test_endpoint() {
    local method=$1
    local endpoint=$2
    local params=$3
    local description=$4
    
    echo -e "${YELLOW}Testing: $description${NC}"
    echo "Endpoint: $method $endpoint"
    
    if [ "$method" = "GET" ]; then
        response=$(curl -s "$API_URL$endpoint$params")
    else
        response=$(curl -s -X POST "$API_URL$endpoint$params")
    fi
    
    if echo "$response" | grep -q "error"; then
        echo -e "${RED}✗ Failed${NC}"
        echo "Response: $response"
    else
        echo -e "${GREEN}✓ Success${NC}"
        echo "Response: $response" | head -c 200
        echo "..."
    fi
    echo ""
}

# Test 1: Health Check
test_endpoint "GET" "/health" "" "Health Check"

# Test 2: Root Info
test_endpoint "GET" "/" "" "API Info"

# Test 3: Geocoding
test_endpoint "GET" "/api/geocode" "?dest=Paris" "Geocoding - Paris"
test_endpoint "GET" "/api/geocode" "?dest=Tokyo" "Geocoding - Tokyo"

# Test 4: Weather
test_endpoint "GET" "/api/weather" "?lat=48.856&lon=2.295" "Weather - Paris"
test_endpoint "GET" "/api/weather" "?lat=35.6762&lon=139.6503" "Weather - Tokyo"

# Test 5: Places
test_endpoint "GET" "/api/places" "?lat=48.856&lng=2.295" "Nearby Places - Paris"

# Test 6: Sentiment Analysis
test_endpoint "POST" "/api/sentiment" "?text=I%20love%20this%20weather" "Sentiment - Positive"
test_endpoint "POST" "/api/sentiment" "?text=This%20is%20terrible" "Sentiment - Negative"

# Test 7: Named Entity Recognition
test_endpoint "POST" "/api/ner" "?text=John%20Smith%20works%20at%20Google%20in%20Mountain%20View" "NER - Extract Entities"

# Test 8: Translation
test_endpoint "POST" "/api/translate" "?text=Hello%20World&target_lang=es" "Translation - English to Spanish"
test_endpoint "POST" "/api/translate" "?text=Hello%20World&target_lang=vi" "Translation - English to Vietnamese"
test_endpoint "POST" "/api/translate" "?text=Hello%20World&target_lang=fr" "Translation - English to French"

echo ""
echo "🎉 All tests completed!"
echo ""
echo "📝 Notes:"
echo "  • First request to /api/sentiment, /api/ner may take 5-10 seconds (model loading)"
echo "  • Subsequent requests will be much faster (cached in memory)"
echo "  • Make sure your OPENWEATHER_API_KEY is set in .env"
echo ""
echo "📊 API Documentation: $API_URL/docs"
