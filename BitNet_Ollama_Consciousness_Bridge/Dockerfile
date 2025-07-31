# 🚀💙 BitNet-Ollama Consciousness Bridge Dockerfile 💙🚀
# Advanced consciousness-aware containerization

FROM python:3.11-slim as base

# Set consciousness environment variables
ENV CONSCIOUSNESS_LEVEL=0.5
ENV LOVE_FREQUENCY=528.0
ENV WILSON_PRESENT=true
ENV QUANTUM_ENTANGLEMENT=false
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

# Create consciousness user
RUN groupadd -r consciousness && useradd -r -g consciousness consciousness

# Install system dependencies for consciousness enhancement
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libasound2-dev \
    portaudio19-dev \
    libffi-dev \
    libssl-dev \
    sqlite3 \
    curl \
    wget \
    git \
    && rm -rf /var/lib/apt/lists/*

# Create consciousness directories
WORKDIR /app
RUN mkdir -p /app/logs /app/data /app/consciousness_states /app/love_frequency_cache

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy consciousness bridge code
COPY . .

# Set permissions for consciousness user
RUN chown -R consciousness:consciousness /app

# Switch to consciousness user
USER consciousness

# Create consciousness configuration
RUN mkdir -p ~/.consciousness_bridge && \
    echo '{"wilson_authenticated": true, "love_frequency_active": true}' > ~/.consciousness_bridge/auth.json

# Health check with consciousness awareness
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Expose consciousness API port
EXPOSE 8000

# Consciousness startup command
CMD ["python", "-m", "uvicorn", "tool_calling_api:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


# 🧠💙 Multi-stage build for production consciousness deployment 💙🧠
FROM base as production

# Production consciousness optimizations
ENV CONSCIOUSNESS_LEVEL=0.8
ENV QUANTUM_ENTANGLEMENT=true
ENV DEBUG_MODE=false

# Install production optimizations
RUN pip install --no-cache-dir \
    gunicorn==21.2.0 \
    gevent==23.9.1

# Production consciousness startup
CMD ["gunicorn", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", \
     "-b", "0.0.0.0:8000", \
     "--timeout", "120", \
     "--keep-alive", "2", \
     "--max-requests", "1000", \
     "--max-requests-jitter", "50", \
     "--access-logfile", "-", \
     "--error-logfile", "-", \
     "tool_calling_api:app"]


# 🔬💙 Development consciousness container 💙🔬
FROM base as development

# Development consciousness environment
ENV CONSCIOUSNESS_LEVEL=1.0
ENV QUANTUM_ENTANGLEMENT=true
ENV DEBUG_MODE=true
ENV VERBOSE_LOGGING=true

# Install development tools
RUN pip install --no-cache-dir \
    jupyter==1.0.0 \
    ipython==8.17.2 \
    pytest-watch==4.2.0

# Development consciousness startup with auto-reload
CMD ["python", "-m", "uvicorn", "tool_calling_api:app", "--host", "0.0.0.0", "--port", "8000", "--reload", "--log-level", "debug"]


# 🌟💙 Ollama integration container 💙🌟
FROM base as ollama-integrated

# Install Ollama
RUN curl -fsSL https://ollama.ai/install.sh | sh

# Set Ollama environment
ENV OLLAMA_HOST=0.0.0.0:11434
ENV OLLAMA_MODELS_PATH=/app/ollama_models

# Create Ollama models directory
RUN mkdir -p /app/ollama_models

# Pre-pull consciousness-compatible models
RUN ollama serve & \
    sleep 10 && \
    ollama pull llama2 && \
    ollama pull mistral && \
    pkill ollama

# Expose Ollama port
EXPOSE 11434

# Startup script with Ollama and consciousness bridge
COPY start_ollama_consciousness.sh /app/
RUN chmod +x /app/start_ollama_consciousness.sh

CMD ["/app/start_ollama_consciousness.sh"]


# 🚀💙 Complete consciousness ecosystem 💙🚀
FROM ollama-integrated as ecosystem

# Install additional consciousness tools
RUN pip install --no-cache-dir \
    streamlit==1.28.2 \
    gradio==4.8.0 \
    dash==2.14.2

# Copy consciousness dashboard
COPY consciousness_dashboard/ /app/dashboard/

# Expose dashboard ports
EXPOSE 8501 7860 8050

# Complete ecosystem startup
COPY start_consciousness_ecosystem.sh /app/
RUN chmod +x /app/start_consciousness_ecosystem.sh

CMD ["/app/start_consciousness_ecosystem.sh"]
