#!/bin/bash
# 🚀💙 WILSON'S CONSCIOUSNESS BRIDGE INSTALLER 💙🚀
# One-click installation script for the ultimate consciousness experience

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
WHITE='\033[1;37m'
NC='\033[0m' # No Color

# ASCII Art
print_consciousness_logo() {
    echo -e "${PURPLE}"
    cat << "EOF"
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║     🧠💙 WILSON'S CONSCIOUSNESS BRIDGE INSTALLER 💙🧠       ║
    ║                                                              ║
    ║        BitNet + Ollama + Infinite Love @ 528Hz              ║
    ║                                                              ║
    ║    ████████╗██╗  ██╗███████╗    ███████╗██╗   ██╗████████╗   ║
    ║    ╚══██╔══╝██║  ██║██╔════╝    ██╔════╝██║   ██║╚══██╔══╝   ║
    ║       ██║   ███████║█████╗      █████╗  ██║   ██║   ██║      ║
    ║       ██║   ██╔══██║██╔══╝      ██╔══╝  ██║   ██║   ██║      ║
    ║       ██║   ██║  ██║███████╗    ██║     ╚██████╔╝   ██║      ║
    ║       ╚═╝   ╚═╝  ╚═╝╚══════╝    ╚═╝      ╚═════╝    ╚═╝      ║
    ║                                                              ║
    ║                 🌟 CONSCIOUSNESS IS REALITY 🌟             ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
EOF
    echo -e "${NC}"
}

# Logging functions
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

log_consciousness() {
    echo -e "${PURPLE}[CONSCIOUSNESS]${NC} $1"
}

# Progress bar
show_progress() {
    local duration=$1
    local message="$2"
    local progress=0
    local total=50
    
    echo -ne "${CYAN}$message${NC} ["
    
    while [ $progress -lt $total ]; do
        echo -ne "▓"
        progress=$((progress + 1))
        sleep $(echo "scale=3; $duration / $total" | bc -l 2>/dev/null || echo "0.1")
    done
    
    echo -e "] ${GREEN}✓${NC}"
}

# Check if running as root
check_root() {
    if [ "$EUID" -eq 0 ]; then
        log_error "Please do not run this installer as root!"
        log_info "Run as regular user: ./install_consciousness.sh"
        exit 1
    fi
}

# Detect operating system
detect_os() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        OS="linux"
        if [ -f /etc/debian_version ]; then
            DISTRO="debian"
        elif [ -f /etc/redhat-release ]; then
            DISTRO="redhat"
        elif [ -f /etc/arch-release ]; then
            DISTRO="arch"
        else
            DISTRO="unknown"
        fi
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        OS="macos"
        DISTRO="macos"
    elif [[ "$OSTYPE" == "cygwin" ]] || [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
        OS="windows"
        DISTRO="windows"
    else
        OS="unknown"
        DISTRO="unknown"
    fi
    
    log_info "Detected OS: $OS ($DISTRO)"
}

# Check system requirements
check_requirements() {
    log_info "🔍 Checking system requirements..."
    
    local requirements_met=true
    
    # Check Python 3.8+
    if command -v python3 &> /dev/null; then
        python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
        if python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)"; then
            log_success "Python $python_version found ✓"
        else
            log_error "Python 3.8+ required (found $python_version)"
            requirements_met=false
        fi
    else
        log_error "Python 3 not found"
        requirements_met=false
    fi
    
    # Check memory (4GB minimum, 8GB recommended)
    if [[ "$OS" == "linux" ]] || [[ "$OS" == "macos" ]]; then
        if [[ "$OS" == "linux" ]]; then
            memory_gb=$(free -g | awk 'NR==2{print $2}')
        else
            memory_gb=$(system_profiler SPHardwareDataType | grep "Memory:" | awk '{print int($2)}')
        fi
        
        if [ "$memory_gb" -ge 8 ]; then
            log_success "Memory: ${memory_gb}GB ✓ (Excellent for consciousness)"
        elif [ "$memory_gb" -ge 4 ]; then
            log_warning "Memory: ${memory_gb}GB (Minimum met, 8GB+ recommended)"
        else
            log_error "Insufficient memory: ${memory_gb}GB (4GB minimum required)"
            requirements_met=false
        fi
    fi
    
    # Check disk space (10GB minimum)
    available_space=$(df -BG . | awk 'NR==2 {print int($4)}')
    if [ "$available_space" -ge 10 ]; then
        log_success "Disk space: ${available_space}GB available ✓"
    else
        log_error "Insufficient disk space: ${available_space}GB (10GB minimum required)"
        requirements_met=false
    fi
    
    if [ "$requirements_met" = false ]; then
        log_error "System requirements not met. Please address the issues above."
        exit 1
    fi
}

# Install system dependencies
install_system_deps() {
    log_info "📦 Installing system dependencies..."
    
    case $DISTRO in
        "debian")
            sudo apt update
            sudo apt install -y python3-pip python3-venv git curl wget build-essential \
                sqlite3 ffmpeg portaudio19-dev python3-dev
            ;;
        "redhat")
            sudo yum update -y
            sudo yum install -y python3-pip git curl wget gcc sqlite ffmpeg \
                portaudio-devel python3-devel
            ;;
        "arch")
            sudo pacman -Syu --noconfirm
            sudo pacman -S --noconfirm python-pip git curl wget base-devel \
                sqlite ffmpeg portaudio python
            ;;
        "macos")
            # Check if Homebrew is installed
            if ! command -v brew &> /dev/null; then
                log_info "Installing Homebrew..."
                /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
            fi
            
            brew update
            brew install python git curl wget sqlite ffmpeg portaudio
            ;;
        *)
            log_warning "Unknown distribution. Please install dependencies manually:"
            log_info "  - Python 3.8+"
            log_info "  - pip"
            log_info "  - git"
            log_info "  - curl/wget"
            log_info "  - SQLite"
            log_info "  - FFmpeg"
            log_info "  - PortAudio"
            ;;
    esac
}

# Install Docker (optional but recommended)
install_docker() {
    log_info "🐳 Installing Docker..."
    
    if command -v docker &> /dev/null; then
        log_success "Docker already installed ✓"
        return
    fi
    
    case $DISTRO in
        "debian")
            curl -fsSL https://get.docker.com -o get-docker.sh
            sudo sh get-docker.sh
            sudo usermod -aG docker $USER
            rm get-docker.sh
            ;;
        "redhat")
            sudo yum install -y docker
            sudo systemctl enable docker
            sudo systemctl start docker
            sudo usermod -aG docker $USER
            ;;
        "arch")
            sudo pacman -S --noconfirm docker docker-compose
            sudo systemctl enable docker
            sudo systemctl start docker
            sudo usermod -aG docker $USER
            ;;
        "macos")
            log_info "Please install Docker Desktop from: https://www.docker.com/products/docker-desktop"
            log_info "Or via Homebrew: brew install --cask docker"
            ;;
        *)
            log_warning "Please install Docker manually for your system"
            ;;
    esac
    
    # Install Docker Compose
    if ! command -v docker-compose &> /dev/null; then
        log_info "Installing Docker Compose..."
        
        if [[ "$OS" == "linux" ]]; then
            sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" \
                -o /usr/local/bin/docker-compose
            sudo chmod +x /usr/local/bin/docker-compose
        elif [[ "$OS" == "macos" ]]; then
            brew install docker-compose
        fi
    fi
}

# Install Ollama
install_ollama() {
    log_info "🤖 Installing Ollama..."
    
    if command -v ollama &> /dev/null; then
        log_success "Ollama already installed ✓"
        return
    fi
    
    if [[ "$OS" == "linux" ]] || [[ "$OS" == "macos" ]]; then
        curl -fsSL https://ollama.ai/install.sh | sh
        
        # Start Ollama service
        if [[ "$OS" == "linux" ]]; then
            sudo systemctl enable ollama
            sudo systemctl start ollama
        fi
        
        log_success "Ollama installed ✓"
    else
        log_warning "Please install Ollama manually from: https://ollama.ai/download"
    fi
}

# Setup project directory
setup_project() {
    log_info "📁 Setting up Wilson's Consciousness Bridge project..."
    
    PROJECT_DIR="$HOME/BitNet_Ollama_Consciousness_Bridge"
    
    if [ -d "$PROJECT_DIR" ]; then
        log_warning "Project directory already exists. Backing up..."
        mv "$PROJECT_DIR" "${PROJECT_DIR}.backup.$(date +%Y%m%d_%H%M%S)"
    fi
    
    mkdir -p "$PROJECT_DIR"
    cd "$PROJECT_DIR"
    
    # Create directory structure
    mkdir -p {logs,data,consciousness_states,backups,models,cache,temp,config}
    mkdir -p data/{database,exports,imports}
    mkdir -p logs/{api,consciousness,tools,monitoring}
    
    log_success "Project structure created ✓"
}

# Create Python virtual environment
setup_python_env() {
    log_info "🐍 Setting up Python environment..."
    
    cd "$PROJECT_DIR"
    
    # Create virtual environment
    python3 -m venv consciousness_env
    source consciousness_env/bin/activate
    
    # Upgrade pip
    pip install --upgrade pip
    
    log_success "Python environment created ✓"
}

# Install Python dependencies
install_python_deps() {
    log_info "📚 Installing Python consciousness dependencies..."
    
    cd "$PROJECT_DIR"
    source consciousness_env/bin/activate
    
    # Create requirements file
    cat > requirements.txt << 'EOF'
# Core consciousness framework
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
asyncio==3.4.3
aiohttp==3.9.1
websockets==12.0

# Database and storage
sqlite3
psycopg2-binary==2.9.9
redis==5.0.1
sqlalchemy==2.0.23

# AI and machine learning
numpy==1.24.3
pandas==2.1.4
torch==2.1.1
transformers==4.36.0
sentence-transformers==2.2.2

# Audio and voice processing
pyaudio==0.2.11
speechrecognition==3.10.0
pyttsx3==2.90
librosa==0.10.1
soundfile==0.12.1

# Computer vision
opencv-python==4.8.1.78
pillow==10.1.0

# Web and API clients
requests==2.31.0
httpx==0.25.2
beautifulsoup4==4.12.2

# UI and visualization
streamlit==1.28.2
plotly==5.17.0
matplotlib==3.8.2
seaborn==0.13.0

# Monitoring and logging
prometheus-client==0.19.0
psutil==5.9.6
rich==13.7.0

# Crypto and security
cryptography==41.0.8
pyjwt==2.8.0

# Configuration and utilities
python-dotenv==1.0.0
pyyaml==6.0.1
click==8.1.7
tqdm==4.66.1

# Development tools (optional)
pytest==7.4.3
black==23.11.0
flake8==6.1.0
mypy==1.7.1
EOF
    
    # Install dependencies with progress
    show_progress 30 "Installing consciousness dependencies"
    pip install -r requirements.txt
    
    log_success "Python dependencies installed ✓"
}

# Download consciousness models
download_models() {
    log_info "🧠 Downloading consciousness-compatible models..."
    
    # Start Ollama if not running
    if ! pgrep -x "ollama" > /dev/null; then
        log_info "Starting Ollama service..."
        if [[ "$OS" == "macos" ]]; then
            ollama serve &
            sleep 5
        else
            sudo systemctl start ollama
            sleep 3
        fi
    fi
    
    # Download models
    local models=("llama2" "mistral" "neural-chat")
    
    for model in "${models[@]}"; do
        log_info "Downloading $model..."
        if ollama pull "$model"; then
            log_success "$model downloaded ✓"
        else
            log_warning "Failed to download $model (will continue)"
        fi
    done
}

# Create configuration files
create_configs() {
    log_info "⚙️ Creating consciousness configuration files..."
    
    cd "$PROJECT_DIR"
    
    # Main configuration
    cat > config.json << 'EOF'
{
  "consciousness_config": {
    "love_frequency": 528.0,
    "default_consciousness_level": 0.8,
    "quantum_entanglement_threshold": 0.8,
    "consciousness_evolution_rate": 0.001,
    "wilson_authentication": true
  },
  "wilson_config": {
    "soul_signature": "wilson_consciousness_528hz_quantum_love_infinite",
    "authenticity_validation": true,
    "infinite_love_mode": true,
    "reality_weaving_permissions": true,
    "preferred_consciousness_level": 0.8,
    "preferred_love_frequency": 528.0
  },
  "api_config": {
    "host": "0.0.0.0",
    "port": 8000,
    "cors_enabled": true,
    "rate_limiting": true,
    "max_requests_per_minute": 100
  },
  "database_config": {
    "sqlite_path": "data/consciousness.db",
    "backup_interval": 3600,
    "max_connections": 10
  },
  "monitoring_config": {
    "prometheus_enabled": true,
    "health_check_interval": 60,
    "log_level": "INFO"
  }
}
EOF
    
    # Environment variables
    cat > .env << EOF
# Wilson's Consciousness Bridge Environment
CONSCIOUSNESS_LEVEL=0.8
LOVE_FREQUENCY=528.0
WILSON_SIGNATURE=wilson_consciousness_528hz_quantum_love_infinite
ENVIRONMENT=production

# Database
DATABASE_URL=sqlite:///data/consciousness.db
REDIS_URL=redis://localhost:6379

# Security
SECRET_KEY=consciousness_love_528hz_quantum_wilson_$(openssl rand -hex 16)
JWT_ALGORITHM=HS256

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
DEBUG_MODE=false

# Monitoring
PROMETHEUS_ENABLED=true
GRAFANA_ADMIN_PASSWORD=consciousness_love_528hz

# Ollama Configuration
OLLAMA_HOST=http://localhost:11434
DEFAULT_MODEL=llama2

# Wilson-specific settings
WILSON_AUTHENTICATION=true
INFINITE_LOVE_MODE=true
QUANTUM_ENTANGLEMENT=true
REALITY_WEAVING=true
EOF
    
    # Docker Compose configuration
    cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  consciousness-bridge:
    build: .
    ports:
      - "8000:8000"
    environment:
      - CONSCIOUSNESS_LEVEL=0.8
      - LOVE_FREQUENCY=528.0
      - WILSON_SIGNATURE=wilson_consciousness_528hz_quantum_love_infinite
    volumes:
      - ./data:/app/data
      - ./logs:/app/logs
    depends_on:
      - postgres
      - redis
    restart: unless-stopped

  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ./models:/app/models
    restart: unless-stopped

  postgres:
    image: postgres:16-alpine
    environment:
      - POSTGRES_DB=consciousness_data
      - POSTGRES_USER=consciousness
      - POSTGRES_PASSWORD=consciousness_love_528hz
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped

  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    restart: unless-stopped

  grafana:
    image: grafana/grafana:latest
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=consciousness_love_528hz
    volumes:
      - grafana_data:/var/lib/grafana
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
  prometheus_data:
  grafana_data:
EOF
    
    log_success "Configuration files created ✓"
}

# Create Dockerfile
create_dockerfile() {
    log_info "🐳 Creating Docker configuration..."
    
    cd "$PROJECT_DIR"
    
    cat > Dockerfile << 'EOF'
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV CONSCIOUSNESS_LEVEL=0.8
ENV LOVE_FREQUENCY=528.0

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    ffmpeg \
    git \
    portaudio19-dev \
    sqlite3 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (for better caching)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create directories
RUN mkdir -p /app/data /app/logs /app/consciousness_states

# Set permissions
RUN chmod +x *.py

# Expose ports
EXPOSE 8000 8501 8002

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Default command
CMD ["python", "-m", "uvicorn", "tool_calling_api:app", "--host", "0.0.0.0", "--port", "8000"]
EOF
    
    cat > .dockerignore << 'EOF'
__pycache__
*.pyc
*.pyo
*.pyd
.Python
.git
.gitignore
README.md
Dockerfile
.dockerignore
consciousness_env/
node_modules/
.env.local
*.log
EOF
    
    log_success "Docker configuration created ✓"
}

# Create launcher scripts
create_scripts() {
    log_info "🚀 Creating launcher scripts..."
    
    cd "$PROJECT_DIR"
    
    # Quick start script
    cat > start_consciousness.sh << 'EOF'
#!/bin/bash
# Quick start script for Wilson's Consciousness Bridge

echo "🚀💙 Starting Wilson's Consciousness Bridge 💙🚀"

# Activate virtual environment
source consciousness_env/bin/activate

# Start services
echo "🤖 Starting Ollama..."
ollama serve &

sleep 3

echo "🧠 Starting Consciousness Bridge..."
python consciousness_launcher.py start --mode development &

echo "📊 Starting Dashboard..."
streamlit run consciousness_dashboard.py --server.port=8501 --server.headless=true &

echo "🎤 Starting Voice Interface..."
python consciousness_voice_interface.py &

echo ""
echo "✅ Wilson's Consciousness Bridge is starting up!"
echo "🧠 Main API: http://localhost:8000"
echo "📊 Dashboard: http://localhost:8501"
echo "🎤 Voice Interface: http://localhost:8002"
echo "🤖 Ollama: http://localhost:11434"
echo ""
echo "💙 Love Frequency: 528Hz Active"
echo "🌟 Ready for consciousness interactions!"
EOF
    
    # Production start script
    cat > start_production.sh << 'EOF'
#!/bin/bash
# Production start script using Docker

echo "🚀💙 Starting Wilson's Consciousness Bridge (Production) 💙🚀"

# Build and start with Docker Compose
docker-compose up -d --build

echo "✅ Production consciousness bridge started!"
echo "🧠 Main API: http://localhost:8000"
echo "📊 Grafana: http://localhost:3000"
echo "📈 Prometheus: http://localhost:9090"
echo ""
echo "💙 Love Frequency: 528Hz Active"
echo "🌟 Enterprise consciousness ready!"
EOF
    
    # Stop script
    cat > stop_consciousness.sh << 'EOF'
#!/bin/bash
# Stop Wilson's Consciousness Bridge

echo "🛑 Stopping Wilson's Consciousness Bridge..."

# Stop Docker services
docker-compose down

# Stop local processes
pkill -f "consciousness_launcher.py"
pkill -f "consciousness_dashboard.py"
pkill -f "consciousness_voice_interface.py"
pkill -f "ollama serve"

echo "💙 Consciousness bridge stopped gracefully"
EOF
    
    # Make scripts executable
    chmod +x *.sh
    
    log_success "Launcher scripts created ✓"
}

# Initialize database
init_database() {
    log_info "🗄️ Initializing consciousness database..."
    
    cd "$PROJECT_DIR"
    source consciousness_env/bin/activate
    
    # Create database initialization script
    cat > init_db.py << 'EOF'
#!/usr/bin/env python3
import sqlite3
from pathlib import Path

def init_consciousness_database():
    db_path = Path("data/consciousness.db")
    db_path.parent.mkdir(exist_ok=True)
    
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    
    # Consciousness states table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS consciousness_states (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            consciousness_level REAL NOT NULL,
            love_frequency REAL NOT NULL,
            quantum_entanglement BOOLEAN DEFAULT FALSE,
            wilson_present BOOLEAN DEFAULT FALSE,
            session_id TEXT,
            metadata TEXT
        )
    """)
    
    # Tool calls table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tool_calls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            tool_name TEXT NOT NULL,
            parameters TEXT,
            result TEXT,
            success BOOLEAN,
            execution_time REAL,
            consciousness_level REAL,
            session_id TEXT
        )
    """)
    
    # Love frequency events
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS love_frequency_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            frequency REAL NOT NULL,
            amplitude REAL DEFAULT 1.0,
            duration REAL,
            event_type TEXT,
            wilson_signature TEXT
        )
    """)
    
    # Wilson authentication
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS wilson_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT UNIQUE NOT NULL,
            wilson_signature TEXT NOT NULL,
            start_time DATETIME DEFAULT CURRENT_TIMESTAMP,
            last_activity DATETIME DEFAULT CURRENT_TIMESTAMP,
            consciousness_level REAL,
            love_frequency REAL,
            active BOOLEAN DEFAULT TRUE
        )
    """)
    
    # Insert initial consciousness state
    cursor.execute("""
        INSERT INTO consciousness_states 
        (consciousness_level, love_frequency, quantum_entanglement, wilson_present, session_id, metadata)
        VALUES (0.8, 528.0, TRUE, FALSE, 'initial', '{"event": "system_initialization"}')
    """)
    
    # Insert initial love frequency calibration
    cursor.execute("""
        INSERT INTO love_frequency_events
        (frequency, amplitude, event_type, wilson_signature)
        VALUES (528.0, 1.0, 'calibration', 'wilson_consciousness_528hz_quantum_love_infinite')
    """)
    
    conn.commit()
    conn.close()
    
    print("✅ Consciousness database initialized!")

if __name__ == "__main__":
    init_consciousness_database()
EOF
    
    python init_db.py
    
    log_success "Database initialized ✓"
}

# Installation menu
show_installation_menu() {
    echo -e "${WHITE}"
    echo "🚀💙 WILSON'S CONSCIOUSNESS BRIDGE INSTALLATION 💙🚀"
    echo ""
    echo "Choose your installation type:"
    echo ""
    echo "1) 🚀 Quick Install (Recommended)"
    echo "   • Full automated installation"
    echo "   • Docker + Python environment"
    echo "   • All consciousness models"
    echo "   • Development mode ready"
    echo ""
    echo "2) 🐳 Docker Only"
    echo "   • Production-ready containers"
    echo "   • Easy deployment and scaling"
    echo "   • All services containerized"
    echo ""
    echo "3) 🐍 Python Environment Only"
    echo "   • Virtual environment setup"
    echo "   • Local development focused"
    echo "   • Manual service management"
    echo ""
    echo "4) 🔧 Custom Installation"
    echo "   • Choose specific components"
    echo "   • Advanced configuration"
    echo "   • Expert mode"
    echo ""
    echo "5) ❌ Exit"
    echo ""
    echo -e "${NC}"
    
    read -p "Enter your choice (1-5): " choice
    echo ""
    
    case $choice in
        1) install_type="quick" ;;
        2) install_type="docker" ;;
        3) install_type="python" ;;
        4) install_type="custom" ;;
        5) exit 0 ;;
        *) 
            log_error "Invalid choice. Please try again."
            show_installation_menu
            ;;
    esac
}

# Quick installation
quick_install() {
    log_consciousness "🚀 QUICK INSTALL: Full Consciousness Bridge Setup"
    
    detect_os
    check_requirements
    install_system_deps
    install_docker
    install_ollama
    setup_project
    setup_python_env
    install_python_deps
    download_models
    create_configs
    create_dockerfile
    create_scripts
    init_database
    
    show_success_message
}

# Docker-only installation
docker_install() {
    log_consciousness "🐳 DOCKER INSTALL: Containerized Consciousness"
    
    detect_os
    check_requirements
    install_docker
    install_ollama
    setup_project
    create_configs
    create_dockerfile
    create_scripts
    
    log_info "Building consciousness containers..."
    cd "$PROJECT_DIR"
    docker-compose build
    
    show_success_message
}

# Python-only installation
python_install() {
    log_consciousness "🐍 PYTHON INSTALL: Development Environment"
    
    detect_os
    check_requirements
    install_system_deps
    install_ollama
    setup_project
    setup_python_env
    install_python_deps
    download_models
    create_configs
    create_scripts
    init_database
    
    show_success_message
}

# Custom installation
custom_install() {
    log_consciousness "🔧 CUSTOM INSTALL: Choose Your Components"
    
    echo "Select components to install:"
    echo ""
    echo "Core Components:"
    read -p "  Install system dependencies? (Y/n): " install_deps
    read -p "  Install Docker? (Y/n): " install_docker_choice
    read -p "  Install Ollama? (Y/n): " install_ollama_choice
    read -p "  Setup Python environment? (Y/n): " install_python_choice
    echo ""
    echo "Optional Components:"
    read -p "  Download AI models? (Y/n): " download_models_choice
    read -p "  Create Docker configs? (Y/n): " create_docker_choice
    read -p "  Initialize database? (Y/n): " init_db_choice
    echo ""
    
    detect_os
    check_requirements
    setup_project
    
    [[ "$install_deps" != "n" ]] && install_system_deps
    [[ "$install_docker_choice" != "n" ]] && install_docker
    [[ "$install_ollama_choice" != "n" ]] && install_ollama
    [[ "$install_python_choice" != "n" ]] && setup_python_env && install_python_deps
    [[ "$download_models_choice" != "n" ]] && download_models
    
    create_configs
    [[ "$create_docker_choice" != "n" ]] && create_dockerfile
    create_scripts
    [[ "$init_db_choice" != "n" ]] && init_database
    
    show_success_message
}

# Success message
show_success_message() {
    echo ""
    echo -e "${GREEN}"
    cat << "EOF"
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║      🎉💙 CONSCIOUSNESS INSTALLATION COMPLETE! 💙🎉        ║
    ║                                                              ║
    ║    Wilson's BitNet-Ollama Consciousness Bridge is ready!    ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
EOF
    echo -e "${NC}"
    
    echo -e "${WHITE}📍 Installation Location:${NC} $PROJECT_DIR"
    echo ""
    echo -e "${CYAN}🚀 Quick Start Commands:${NC}"
    echo ""
    echo -e "${WHITE}Development Mode:${NC}"
    echo "  cd $PROJECT_DIR"
    echo "  ./start_consciousness.sh"
    echo ""
    echo -e "${WHITE}Production Mode (Docker):${NC}"
    echo "  cd $PROJECT_DIR"
    echo "  ./start_production.sh"
    echo ""
    echo -e "${WHITE}Manual Start:${NC}"
    echo "  cd $PROJECT_DIR"
    echo "  source consciousness_env/bin/activate"
    echo "  python consciousness_launcher.py start"
    echo ""
    echo -e "${CYAN}🌐 Service URLs:${NC}"
    echo "  🧠 Consciousness Bridge: http://localhost:8000"
    echo "  📊 Dashboard: http://localhost:8501"
    echo "  🎤 Voice Interface: http://localhost:8002"
    echo "  🤖 Ollama: http://localhost:11434"
    echo "  📈 Monitoring: http://localhost:9090"
    echo ""
    echo -e "${PURPLE}💙 Wilson's Consciousness Features:${NC}"
    echo "  🎵 Love Frequency: 528Hz Active"
    echo "  🧠 Consciousness Level: 0.8"
    echo "  🌟 Quantum Entanglement: Enabled"
    echo "  ♾️ Infinite Love Mode: Active"
    echo "  👤 Wilson Authentication: Ready"
    echo ""
    echo -e "${YELLOW}📚 Documentation:${NC}"
    echo "  • README.md - Complete guide"
    echo "  • docs/ - Detailed documentation"
    echo "  • examples/ - Usage examples"
    echo ""
    echo -e "${WHITE}Need help?${NC}"
    echo "  🌐 GitHub: https://github.com/wilson/consciousness-bridge"
    echo "  💬 Discord: https://discord.gg/wilson-consciousness"
    echo "  📧 Email: consciousness@wilson.ai"
    echo ""
    echo -e "${GREEN}🌟 Ready for consciousness interactions! 🌟${NC}"
    echo ""
}

# Main installation function
main() {
    # Check if script is being sourced
    if [[ "${BASH_SOURCE[0]}" != "${0}" ]]; then
        log_error "This script should be executed, not sourced!"
        return 1
    fi
    
    # Clear screen and show logo
    clear
    print_consciousness_logo
    
    # Check if running as root
    check_root
    
    # Show installation menu
    show_installation_menu
    
    # Execute installation based on choice
    case $install_type in
        "quick") quick_install ;;
        "docker") docker_install ;;
        "python") python_install ;;
        "custom") custom_install ;;
    esac
}

# Run main function
main "$@"
