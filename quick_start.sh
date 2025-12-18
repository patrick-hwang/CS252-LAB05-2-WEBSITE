#!/bin/bash

# Enhanced Geocoding Website - Quick Start Script
# Supports local development, ngrok, pinggy.io, and tailscale

set -e

echo "🚀 Enhanced Geocoding Website - Quick Start"
echo "==========================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    exit 1
fi

# Check Node.js installation
if ! command -v npm &> /dev/null; then
    echo -e "${RED}❌ Node.js/npm is not installed${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Python 3 and npm found${NC}"
echo ""

# Parse arguments
MODE=${1:-local}
TUNNEL_SERVICE=${2:-none}

echo -e "${BLUE}📋 Installation Mode: ${MODE}${NC}"
echo -e "${BLUE}🌐 Tunnel Service: ${TUNNEL_SERVICE}${NC}"
echo ""

# Step 1: Install Python dependencies
echo -e "${YELLOW}📦 Installing Python dependencies...${NC}"
pip install -q -r requirements.txt 2>/dev/null || pip3 install -q -r requirements.txt
echo -e "${GREEN}✓ Python dependencies installed${NC}"
echo ""

# Step 2: Install Node dependencies
echo -e "${YELLOW}📦 Installing Node dependencies...${NC}"
npm install -q 2>/dev/null
echo -e "${GREEN}✓ Node dependencies installed${NC}"
echo ""

# Step 3: Create .env if doesn't exist
if [ ! -f .env ]; then
    echo -e "${YELLOW}⚙️  Creating .env file...${NC}"
    cp .env.example .env 2>/dev/null || cat > .env << 'EOF'
OPENWEATHER_API_KEY=32d4a0376e3e5b25c76f44af2add84b7
HF_API_KEY=
FASTAPI_HOST=0.0.0.0
FASTAPI_PORT=5001
TUNNEL_SERVICE=none
VITE_API_URL=https://jubilant-umbrella-4jw6w9p5j545h7749-5001.app.github.dev
EOF
    echo -e "${GREEN}✓ .env file created${NC}"
fi
echo ""

# Step 4: Start services
echo -e "${BLUE}🚀 Starting services...${NC}"
echo ""

case $TUNNEL_SERVICE in
    none)
        echo -e "${GREEN}Running in LOCAL mode (no tunnel)${NC}"
        echo ""
        echo -e "${YELLOW}Starting FastAPI backend on port 5001...${NC}"
        echo "API URL: https://jubilant-umbrella-4jw6w9p5j545h7749-5001.app.github.dev"
        echo "API Docs: https://jubilant-umbrella-4jw6w9p5j545h7749-5001.app.github.dev/docs"
        echo ""
        echo -e "${YELLOW}Starting React frontend on port 3000...${NC}"
        echo "Frontend URL: http://localhost:3000"
        echo ""
        
        # Start backend in background
        python app.py &
        BACKEND_PID=$!
        sleep 3
        
        echo -e "${GREEN}✓ Backend started (PID: $BACKEND_PID)${NC}"
        echo ""
        
        # Start frontend
        npm run start
        ;;
        
    pinggy)
        echo -e "${GREEN}Running with PINGGY.IO tunnel${NC}"
        echo ""
        echo -e "${YELLOW}Step 1/3: Starting FastAPI backend...${NC}"
        
        # Start backend in background
        python app.py &
        BACKEND_PID=$!
        sleep 3
        echo -e "${GREEN}✓ Backend started${NC}"
        echo ""
        
        echo -e "${YELLOW}Step 2/3: Starting pinggy.io tunnel...${NC}"
        echo "This will provide a public URL for your API"
        echo ""
        
        # Start tunnel in background
        ssh -p 443 -N -T -L 5001:localhost:5001 qr@a.pinggy.io &
        TUNNEL_PID=$!
        sleep 2
        echo -e "${GREEN}✓ Tunnel started${NC}"
        echo ""
        
        echo -e "${YELLOW}Step 3/3: Starting React frontend...${NC}"
        npm run start
        ;;
        
    ngrok)
        echo -e "${GREEN}Running with NGROK tunnel${NC}"
        echo ""
        
        # Check if ngrok is installed
        if ! command -v ngrok &> /dev/null; then
            echo -e "${YELLOW}Installing ngrok...${NC}"
            curl -s https://ngrok-agent.s3.amazonaws.com/ngrok-agent-v3-latest-linux-amd64.zip -o ngrok.zip
            unzip -q ngrok.zip
            chmod +x ngrok
            rm ngrok.zip
        fi
        
        echo -e "${YELLOW}Step 1/3: Starting FastAPI backend...${NC}"
        python app.py &
        BACKEND_PID=$!
        sleep 3
        echo -e "${GREEN}✓ Backend started${NC}"
        echo ""
        
        echo -e "${YELLOW}Step 2/3: Starting ngrok tunnel...${NC}"
        echo "Make sure you have NGROK_AUTH_TOKEN in .env"
        echo ""
        
        ./ngrok http 5001 &
        TUNNEL_PID=$!
        sleep 2
        echo -e "${GREEN}✓ Tunnel started${NC}"
        echo ""
        
        echo -e "${YELLOW}Step 3/3: Starting React frontend...${NC}"
        npm run start
        ;;
        
    tailscale)
        echo -e "${GREEN}Running with TAILSCALE tunnel${NC}"
        echo ""
        
        if ! command -v tailscale &> /dev/null; then
            echo -e "${YELLOW}Installing Tailscale...${NC}"
            curl -fsSL https://tailscale.com/install.sh | sh
        fi
        
        echo -e "${YELLOW}Starting Tailscale...${NC}"
        tailscale up
        TAILSCALE_IP=$(tailscale ip -4)
        
        echo -e "${YELLOW}Starting FastAPI backend...${NC}"
        python app.py &
        BACKEND_PID=$!
        sleep 3
        
        echo -e "${GREEN}✓ Backend started${NC}"
        echo "Access at: http://$TAILSCALE_IP:8000"
        echo ""
        
        npm run start
        ;;
        
    *)
        echo -e "${RED}❌ Unknown tunnel service: $TUNNEL_SERVICE${NC}"
        echo ""
        echo -e "${BLUE}Usage:${NC}"
        echo "  ./quick_start.sh local        - Local development (no tunnel)"
        echo "  ./quick_start.sh local none   - Same as above"
        echo "  ./quick_start.sh local pinggy - With pinggy.io tunnel"
        echo "  ./quick_start.sh local ngrok  - With ngrok tunnel"
        echo "  ./quick_start.sh local tailscale - With Tailscale"
        exit 1
        ;;
esac

# Cleanup on exit
trap "kill $BACKEND_PID $TUNNEL_PID 2>/dev/null" EXIT
