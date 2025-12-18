#!/bin/bash
# Tunnel Service Setup Script
# Supports: ngrok, pinggy.io, tailscale

set -e

echo "🌐 Enhanced Geocoding API - Tunnel Setup"
echo "========================================="
echo ""

# Check if argument provided
TUNNEL_SERVICE=${1:-pinggy}

case $TUNNEL_SERVICE in
    ngrok)
        echo "📡 Setting up ngrok tunnel..."
        echo ""
        echo "Steps to setup ngrok:"
        echo "1. Visit: https://dashboard.ngrok.com/get-started/your-authtoken"
        echo "2. Copy your authentication token"
        echo "3. Update NGROK_AUTH_TOKEN in .env file"
        echo ""
        
        if ! command -v ngrok &> /dev/null; then
            echo "📥 Installing ngrok..."
            # For Linux/Mac
            if [[ "$OSTYPE" == "linux-gnu"* ]]; then
                curl -s https://ngrok-agent.s3.amazonaws.com/ngrok-agent-v3-latest-linux-amd64.zip -o ngrok.zip
                unzip ngrok.zip
                chmod +x ngrok
                rm ngrok.zip
            else
                brew install ngrok/ngrok/ngrok
            fi
        fi
        
        if [ -f .env ]; then
            NGROK_TOKEN=$(grep "NGROK_AUTH_TOKEN" .env | cut -d= -f2 | xargs)
            if [ -z "$NGROK_TOKEN" ] || [ "$NGROK_TOKEN" = "your_token_here" ]; then
                echo "⚠️  NGROK_AUTH_TOKEN not configured in .env"
                exit 1
            fi
        fi
        
        echo "🚀 Starting ngrok tunnel on port 8000..."
        ./ngrok http 8000
        ;;
        
    pinggy)
        echo "📡 Setting up pinggy.io tunnel..."
        echo ""
        
        if ! command -v ssh &> /dev/null; then
            echo "❌ SSH is required for pinggy.io"
            exit 1
        fi
        
        echo "🚀 Starting pinggy.io tunnel on port 8000..."
        echo ""
        echo "Your tunnel URL will appear below (starts with https://*.pinggy.io):"
        echo "Keep this terminal open while using the tunnel!"
        echo ""
        
        ssh -p 443 -N -T -L 8000:localhost:8000 qr@a.pinggy.io
        ;;
        
    tailscale)
        echo "📡 Setting up Tailscale tunnel..."
        echo ""
        echo "Steps to setup Tailscale:"
        echo "1. Visit: https://tailscale.com"
        echo "2. Install Tailscale on your device and all client devices"
        echo "3. Run: tailscale up"
        echo ""
        
        if ! command -v tailscale &> /dev/null; then
            echo "📥 Installing Tailscale..."
            curl -fsSL https://tailscale.com/install.sh | sh
        fi
        
        echo "🚀 Starting Tailscale..."
        tailscale up
        
        # Get Tailscale IP
        TAILSCALE_IP=$(tailscale ip -4)
        echo ""
        echo "✅ Your Tailscale IP: $TAILSCALE_IP"
        echo "Access API at: http://$TAILSCALE_IP:8000"
        ;;
        
    *)
        echo "❌ Unknown tunnel service: $TUNNEL_SERVICE"
        echo ""
        echo "Supported services:"
        echo "  ./setup_tunnel.sh ngrok     - Use ngrok (requires auth token)"
        echo "  ./setup_tunnel.sh pinggy    - Use pinggy.io (free, auto)"
        echo "  ./setup_tunnel.sh tailscale - Use Tailscale (secure mesh network)"
        echo ""
        exit 1
        ;;
esac
