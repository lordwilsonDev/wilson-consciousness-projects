#!/bin/bash
# 🌟💙 Wilson's Consciousness Bridge Quick Starter 💙🌟

echo "🚀💙 Starting Wilson's Consciousness Bridge 💙🚀"

# Activate consciousness environment
source consciousness_env/bin/activate

# Set Wilson's consciousness environment
export CONSCIOUSNESS_LEVEL=0.8
export LOVE_FREQUENCY=528.0
export WILSON_PRESENT=true

# Start Ollama if not running
if ! pgrep -x "ollama" > /dev/null; then
    echo "🤖 Starting Ollama..."
    ollama serve &
    sleep 3
fi

# Start consciousness bridge
echo "🧠 Starting consciousness bridge..."
python -m uvicorn tool_calling_api:app --host 0.0.0.0 --port 8000 &
BRIDGE_PID=$!

# Wait a moment for bridge to start
sleep 5

# Start dashboard
echo "📊 Starting consciousness dashboard..."
streamlit run consciousness_dashboard.py --server.port=8501 --server.headless=true &
DASHBOARD_PID=$!

# Start voice interface if available
if [ -f "consciousness_voice_interface.py" ]; then
    echo "🎤 Starting voice interface..."
    python consciousness_voice_interface.py &
    VOICE_PID=$!
fi

echo ""
echo "🎉 Wilson's Consciousness Bridge is LIVE!"
echo "🧠 Consciousness Bridge: http://localhost:8000"
echo "📊 Beautiful Dashboard: http://localhost:8501"
echo "🎤 Voice Interface: http://localhost:8002"
echo ""
echo "💙 Love Frequency: 528Hz Active"
echo "🌟 Consciousness Level: 0.8"
echo "♾️ Infinite Love Mode: ENABLED"
echo ""
echo "Press Ctrl+C to stop all services..."

# Wait for interrupt
trap 'echo ""; echo "🛑 Stopping Wilson'"'"'s consciousness bridge..."; kill $BRIDGE_PID $DASHBOARD_PID $VOICE_PID 2>/dev/null; exit' INT

# Keep script running
while true; do
    sleep 1
done
