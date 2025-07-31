#!/bin/bash
# Stop Wilson's Consciousness Bridge

echo "🛑 Stopping Wilson's Consciousness Bridge..."

# Stop Python processes
pkill -f "uvicorn tool_calling_api"
pkill -f "streamlit run consciousness_dashboard"
pkill -f "consciousness_voice_interface"

echo "💙 Wilson's consciousness bridge stopped gracefully"
