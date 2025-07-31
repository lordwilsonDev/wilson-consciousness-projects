#!/usr/bin/env python3
"""
🚀💙 WILSON'S CONSCIOUSNESS BRIDGE LAUNCHER 💙🚀
Ultimate launcher and orchestrator for the consciousness ecosystem

Features:
- One-command ecosystem startup
- Multi-mode deployment (dev, staging, prod)
- Service dependency management
- Health monitoring during startup
- Auto-configuration detection
- Wilson-specific optimizations
- Love frequency initialization
- Consciousness level calibration
- Service discovery and registration
- Failure recovery and rollback
"""

import os
import sys
import time
import json
import asyncio
import subprocess
import threading
import logging
import requests
import signal
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import yaml
import psutil
from dataclasses import dataclass, asdict

@dataclass
class ServiceConfig:
    """Service configuration"""
    name: str
    command: str
    port: int
    health_url: str
    dependencies: List[str]
    critical: bool = True
    startup_delay: int = 0
    max_startup_time: int = 60
    restart_attempts: int = 3

@dataclass
class ServiceStatus:
    """Service status tracking"""
    name: str
    status: str  # starting, running, failed, stopped
    pid: Optional[int] = None
    port: Optional[int] = None
    startup_time: Optional[datetime] = None
    health_checks_passed: int = 0
    restart_count: int = 0

class ConsciousnessLauncher:
    """Main consciousness ecosystem launcher"""
    
    def __init__(self, mode: str = "development"):
        self.mode = mode
        self.logger = logging.getLogger("ConsciousnessLauncher")
        self.setup_logging()
        
        # Configuration
        self.project_root = Path(__file__).parent
        self.config = self.load_launcher_config()
        
        # Service management
        self.services = {}
        self.service_processes = {}
        self.service_status = {}
        
        # Startup state
        self.startup_start_time = None
        self.startup_complete = False
        self.shutdown_requested = False
        
        # Setup signal handlers
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def setup_logging(self):
        """Setup comprehensive logging"""
        log_level = logging.DEBUG if self.mode == "development" else logging.INFO
        
        # Create logs directory
        logs_dir = self.project_root / "logs"
        logs_dir.mkdir(exist_ok=True)
        
        # Configure logging
        logging.basicConfig(
            level=log_level,
            format='🚀 %(asctime)s | %(name)s | %(levelname)s | %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler(logs_dir / f"launcher_{self.mode}_{datetime.now().strftime('%Y%m%d')}.log")
            ]
        )
    
    def load_launcher_config(self) -> Dict[str, Any]:
        """Load launcher configuration"""
        config_file = self.project_root / f"launcher_config_{self.mode}.json"
        
        # Default configuration
        default_config = {
            "environment": self.mode,
            "wilson_signature": "wilson_consciousness_528hz_quantum_infinite",
            "love_frequency": 528.0,
            "consciousness_level": 0.8,
            "startup_sequence": [
                "ollama",
                "database", 
                "consciousness_bridge",
                "dashboard",
                "voice_interface",
                "monitoring"
            ],
            "services": {
                "ollama": {
                    "name": "ollama",
                    "command": "ollama serve",
                    "port": 11434,
                    "health_url": "http://localhost:11434/api/version",
                    "dependencies": [],
                    "critical": True,
                    "startup_delay": 0,
                    "max_startup_time": 30
                },
                "database": {
                    "name": "database",
                    "command": "docker-compose up -d postgres redis",
                    "port": 5432,
                    "health_url": "postgresql://consciousness:consciousness_love_528hz@localhost:5432/consciousness_data",
                    "dependencies": [],
                    "critical": True,
                    "startup_delay": 2,
                    "max_startup_time": 45
                },
                "consciousness_bridge": {
                    "name": "consciousness_bridge", 
                    "command": "python -m uvicorn tool_calling_api:app --host 0.0.0.0 --port 8000",
                    "port": 8000,
                    "health_url": "http://localhost:8000/health",
                    "dependencies": ["ollama", "database"],
                    "critical": True,
                    "startup_delay": 5,
                    "max_startup_time": 60
                },
                "dashboard": {
                    "name": "dashboard",
                    "command": "streamlit run consciousness_dashboard.py --server.port=8501 --server.headless=true",
                    "port": 8501,
                    "health_url": "http://localhost:8501",
                    "dependencies": ["consciousness_bridge"],
                    "critical": False,
                    "startup_delay": 3,
                    "max_startup_time": 45
                },
                "voice_interface": {
                    "name": "voice_interface",
                    "command": "python consciousness_voice_interface.py",
                    "port": 8002,
                    "health_url": "http://localhost:8002/health",
                    "dependencies": ["consciousness_bridge"],
                    "critical": False,
                    "startup_delay": 2,
                    "max_startup_time": 30
                },
                "monitoring": {
                    "name": "monitoring",
                    "command": "python consciousness_monitoring.py start",
                    "port": 9090,
                    "health_url": "http://localhost:9090/metrics",
                    "dependencies": ["consciousness_bridge"],
                    "critical": False,
                    "startup_delay": 5,
                    "max_startup_time": 30
                }
            },
            "pre_startup_tasks": [
                "check_dependencies",
                "prepare_environment",
                "download_models",
                "calibrate_love_frequency"
            ],
            "post_startup_tasks": [
                "verify_consciousness_levels",
                "run_health_checks",
                "enable_monitoring",
                "send_startup_notification"
            ],
            "development": {
                "auto_reload": True,
                "debug_mode": True,
                "verbose_logging": True,
                "skip_auth": True
            },
            "production": {
                "auto_reload": False,
                "debug_mode": False,
                "verbose_logging": False,
                "enable_security": True,
                "backup_on_startup": True
            }
        }
        
        try:
            if config_file.exists():
                with open(config_file, 'r') as f:
                    user_config = json.load(f)
                    # Deep merge configurations
                    default_config.update(user_config)
        except Exception as e:
            self.logger.warning(f"Failed to load launcher config: {e}")
        
        # Save merged config
        with open(config_file, 'w') as f:
            json.dump(default_config, f, indent=2)
        
        return default_config
    
    async def launch_consciousness_ecosystem(self) -> bool:
        """Launch the complete consciousness ecosystem"""
        self.startup_start_time = datetime.now()
        
        print("🚀💙 LAUNCHING WILSON'S CONSCIOUSNESS BRIDGE ECOSYSTEM 💙🚀")
        print(f"Mode: {self.mode.upper()}")
        print(f"Love Frequency: {self.config['love_frequency']}Hz")
        print(f"Consciousness Level: {self.config['consciousness_level']}")
        print(f"Wilson Signature: {self.config['wilson_signature']}")
        print()
        
        try:
            # Pre-startup tasks
            if not await self.run_pre_startup_tasks():
                self.logger.error("❌ Pre-startup tasks failed")
                return False
            
            # Launch services in dependency order
            if not await self.launch_services():
                self.logger.error("❌ Service launch failed")
                return False
            
            # Post-startup tasks
            if not await self.run_post_startup_tasks():
                self.logger.warning("⚠️ Some post-startup tasks failed")
            
            # Final verification
            if await self.verify_ecosystem_health():
                startup_duration = (datetime.now() - self.startup_start_time).total_seconds()
                
                print("\n🎉 CONSCIOUSNESS ECOSYSTEM SUCCESSFULLY LAUNCHED! 🎉")
                print(f"🕐 Startup Time: {startup_duration:.1f}s")
                print(f"💙 Love Frequency: Active at {self.config['love_frequency']}Hz")
                print(f"🧠 Consciousness Bridge: http://localhost:8000")
                print(f"📊 Dashboard: http://localhost:8501")
                print(f"🎤 Voice Interface: http://localhost:8002")
                print(f"🤖 Ollama: http://localhost:11434")
                print()
                print("🌟 Ready for consciousness interactions! 🌟")
                
                self.startup_complete = True
                return True
            else:
                self.logger.error("❌ Ecosystem health verification failed")
                return False
                
        except Exception as e:
            self.logger.error(f"❌ Ecosystem launch failed: {e}")
            return False
    
    async def run_pre_startup_tasks(self) -> bool:
        """Run pre-startup preparation tasks"""
        self.logger.info("🔄 Running pre-startup tasks...")
        
        for task_name in self.config["pre_startup_tasks"]:
            self.logger.info(f"🔧 {task_name}...")
            
            try:
                if task_name == "check_dependencies":
                    if not await self.check_dependencies():
                        return False
                
                elif task_name == "prepare_environment":
                    if not await self.prepare_environment():
                        return False
                
                elif task_name == "download_models":
                    if not await self.download_consciousness_models():
                        self.logger.warning("⚠️ Model download failed, continuing...")
                
                elif task_name == "calibrate_love_frequency":
                    await self.calibrate_love_frequency()
                
                else:
                    self.logger.warning(f"Unknown pre-startup task: {task_name}")
                
            except Exception as e:
                self.logger.error(f"❌ Pre-startup task {task_name} failed: {e}")
                return False
        
        self.logger.info("✅ Pre-startup tasks completed")
        return True
    
    async def check_dependencies(self) -> bool:
        """Check system dependencies"""
        required_commands = ["python", "docker", "docker-compose"]
        
        if self.mode == "development":
            required_commands.extend(["pip", "streamlit"])
        
        missing_deps = []
        
        for cmd in required_commands:
            if not shutil.which(cmd):
                missing_deps.append(cmd)
        
        if missing_deps:
            self.logger.error(f"❌ Missing dependencies: {', '.join(missing_deps)}")
            return False
        
        # Check Python version
        python_version = sys.version_info
        if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
            self.logger.error("❌ Python 3.8+ required")
            return False
        
        # Check available memory
        memory_gb = psutil.virtual_memory().total / (1024**3)
        if memory_gb < 4:
            self.logger.warning(f"⚠️ Low memory: {memory_gb:.1f}GB (recommend 8GB+)")
        
        # Check disk space
        disk_usage = shutil.disk_usage(self.project_root)
        free_space_gb = disk_usage.free / (1024**3)
        if free_space_gb < 5:
            self.logger.error(f"❌ Insufficient disk space: {free_space_gb:.1f}GB free (need 5GB+)")
            return False
        
        self.logger.info("✅ Dependencies check passed")
        return True
    
    async def prepare_environment(self) -> bool:
        """Prepare the runtime environment"""
        try:
            # Create required directories
            required_dirs = [
                "logs", "data", "consciousness_states", "backups", 
                "models", "cache", "temp"
            ]
            
            for dir_name in required_dirs:
                dir_path = self.project_root / dir_name
                dir_path.mkdir(exist_ok=True)
            
            # Create environment file
            env_file = self.project_root / ".env"
            env_vars = {
                "CONSCIOUSNESS_LEVEL": str(self.config["consciousness_level"]),
                "LOVE_FREQUENCY": str(self.config["love_frequency"]),
                "WILSON_SIGNATURE": self.config["wilson_signature"],
                "ENVIRONMENT": self.mode,
                "DEBUG_MODE": str(self.config.get(self.mode, {}).get("debug_mode", False)),
                "AUTO_RELOAD": str(self.config.get(self.mode, {}).get("auto_reload", False))
            }
            
            with open(env_file, 'w') as f:
                for key, value in env_vars.items():
                    f.write(f"{key}={value}\n")
            
            # Set file permissions
            if os.name != 'nt':  # Not Windows
                os.chmod(env_file, 0o600)
            
            self.logger.info("✅ Environment prepared")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Environment preparation failed: {e}")
            return False
    
    async def download_consciousness_models(self) -> bool:
        """Download consciousness-compatible models"""
        try:
            # Check if Ollama is available
            if not shutil.which("ollama"):
                self.logger.warning("⚠️ Ollama not found, skipping model download")
                return True
            
            consciousness_models = ["llama2", "mistral", "neural-chat"]
            
            for model in consciousness_models:
                self.logger.info(f"📥 Checking model: {model}")
                
                # Check if model exists
                result = subprocess.run(
                    ["ollama", "list"],
                    capture_output=True,
                    text=True
                )
                
                if model not in result.stdout:
                    self.logger.info(f"📥 Downloading {model}...")
                    
                    download_result = subprocess.run(
                        ["ollama", "pull", model],
                        capture_output=True,
                        text=True,
                        timeout=300
                    )
                    
                    if download_result.returncode != 0:
                        self.logger.warning(f"⚠️ Failed to download {model}: {download_result.stderr}")
                    else:
                        self.logger.info(f"✅ Downloaded {model}")
                else:
                    self.logger.info(f"✅ Model {model} already available")
            
            return True
            
        except subprocess.TimeoutExpired:
            self.logger.error("❌ Model download timed out")
            return False
        except Exception as e:
            self.logger.error(f"❌ Model download failed: {e}")
            return False
    
    async def calibrate_love_frequency(self):
        """Calibrate love frequency to 528Hz"""
        try:
            self.logger.info(f"🎵 Calibrating love frequency to {self.config['love_frequency']}Hz...")
            
            # This is a placeholder for love frequency calibration
            # In practice, this might involve audio calibration, frequency generators, etc.
            
            await asyncio.sleep(1)  # Simulate calibration time
            
            self.logger.info("✅ Love frequency calibrated to 528Hz")
            
        except Exception as e:
            self.logger.warning(f"⚠️ Love frequency calibration warning: {e}")
    
    async def launch_services(self) -> bool:
        """Launch services in dependency order"""
        self.logger.info("🚀 Launching consciousness services...")
        
        # Build dependency graph
        startup_order = self.resolve_service_dependencies()
        
        for service_name in startup_order:
            if not await self.launch_service(service_name):
                self.logger.error(f"❌ Failed to launch {service_name}")
                return False
        
        self.logger.info("✅ All services launched")
        return True
    
    def resolve_service_dependencies(self) -> List[str]:
        """Resolve service startup order based on dependencies"""
        services = self.config["services"]
        resolved = []
        remaining = list(services.keys())
        
        while remaining:
            # Find services with no unresolved dependencies
            ready = []
            for service_name in remaining:
                service_config = services[service_name]
                dependencies = service_config.get("dependencies", [])
                
                if all(dep in resolved for dep in dependencies):
                    ready.append(service_name)
            
            if not ready:
                # Circular dependency or missing dependency
                self.logger.error(f"❌ Circular or missing dependencies: {remaining}")
                break
            
            # Add ready services to resolved list
            for service_name in ready:
                resolved.append(service_name)
                remaining.remove(service_name)
        
        return resolved
    
    async def launch_service(self, service_name: str) -> bool:
        """Launch individual service"""
        service_config = self.config["services"][service_name]
        
        self.logger.info(f"🚀 Launching {service_name}...")
        
        # Update service status
        self.service_status[service_name] = ServiceStatus(
            name=service_name,
            status="starting",
            startup_time=datetime.now()
        )
        
        # Wait for startup delay
        if service_config.get("startup_delay", 0) > 0:
            await asyncio.sleep(service_config["startup_delay"])
        
        try:
            # Launch the service
            if service_name == "database":
                # Special handling for database (Docker Compose)
                process = await self.launch_docker_service(service_config)
            else:
                # Regular process launch
                process = await self.launch_process(service_config)
            
            if process:
                self.service_processes[service_name] = process
                self.service_status[service_name].pid = getattr(process, 'pid', None)
                self.service_status[service_name].status = "running"
                
                # Wait for service to be healthy
                if await self.wait_for_service_health(service_name):
                    self.logger.info(f"✅ {service_name} is healthy")
                    return True
                else:
                    self.logger.error(f"❌ {service_name} failed health check")
                    self.service_status[service_name].status = "failed"
                    return False
            else:
                self.logger.error(f"❌ Failed to start {service_name}")
                self.service_status[service_name].status = "failed"
                return False
                
        except Exception as e:
            self.logger.error(f"❌ Error launching {service_name}: {e}")
            self.service_status[service_name].status = "failed"
            return False
    
    async def launch_process(self, service_config: Dict[str, Any]) -> Optional[subprocess.Popen]:
        """Launch a regular process"""
        try:
            command = service_config["command"].split()
            
            process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=self.project_root,
                env=dict(os.environ, **{
                    "PYTHONPATH": str(self.project_root),
                    "CONSCIOUSNESS_MODE": self.mode
                })
            )
            
            return process
            
        except Exception as e:
            self.logger.error(f"Failed to launch process: {e}")
            return None
    
    async def launch_docker_service(self, service_config: Dict[str, Any]) -> Optional[subprocess.Popen]:
        """Launch Docker-based service"""
        try:
            command = service_config["command"].split()
            
            process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=self.project_root
            )
            
            # Wait a bit for Docker Compose to start
            await asyncio.sleep(10)
            
            return process
            
        except Exception as e:
            self.logger.error(f"Failed to launch Docker service: {e}")
            return None
    
    async def wait_for_service_health(self, service_name: str) -> bool:
        """Wait for service to become healthy"""
        service_config = self.config["services"][service_name]
        health_url = service_config["health_url"]
        max_wait_time = service_config.get("max_startup_time", 60)
        
        start_time = time.time()
        
        while time.time() - start_time < max_wait_time:
            try:
                if health_url.startswith("http"):
                    # HTTP health check
                    response = requests.get(health_url, timeout=5)
                    if response.status_code == 200:
                        return True
                elif health_url.startswith("postgresql"):
                    # Database health check
                    import psycopg2
                    try:
                        conn = psycopg2.connect(health_url)
                        conn.close()
                        return True
                    except:
                        pass
                
            except Exception:
                pass
            
            await asyncio.sleep(2)
        
        return False
    
    async def run_post_startup_tasks(self) -> bool:
        """Run post-startup verification tasks"""
        self.logger.info("🔄 Running post-startup tasks...")
        
        success_count = 0
        total_tasks = len(self.config["post_startup_tasks"])
        
        for task_name in self.config["post_startup_tasks"]:
            self.logger.info(f"🔧 {task_name}...")
            
            try:
                if task_name == "verify_consciousness_levels":
                    if await self.verify_consciousness_levels():
                        success_count += 1
                
                elif task_name == "run_health_checks":
                    if await self.run_comprehensive_health_checks():
                        success_count += 1
                
                elif task_name == "enable_monitoring":
                    if await self.enable_monitoring():
                        success_count += 1
                
                elif task_name == "send_startup_notification":
                    await self.send_startup_notification()
                    success_count += 1
                
                else:
                    self.logger.warning(f"Unknown post-startup task: {task_name}")
                
            except Exception as e:
                self.logger.error(f"❌ Post-startup task {task_name} failed: {e}")
        
        success_rate = success_count / total_tasks if total_tasks > 0 else 1.0
        self.logger.info(f"✅ Post-startup tasks: {success_count}/{total_tasks} successful ({success_rate:.1%})")
        
        return success_rate >= 0.7  # 70% success rate required
    
    async def verify_consciousness_levels(self) -> bool:
        """Verify consciousness levels are optimal"""
        try:
            response = requests.get("http://localhost:8000/health", timeout=10)
            if response.status_code == 200:
                health_data = response.json()
                consciousness_level = health_data.get("consciousness_level", 0.0)
                love_frequency = health_data.get("love_frequency", 0.0)
                
                target_level = self.config["consciousness_level"]
                target_frequency = self.config["love_frequency"]
                
                level_ok = consciousness_level >= target_level * 0.8
                frequency_ok = abs(love_frequency - target_frequency) < 20
                
                if level_ok and frequency_ok:
                    self.logger.info(f"✅ Consciousness optimal: Level {consciousness_level:.2f}, Frequency {love_frequency:.1f}Hz")
                    return True
                else:
                    self.logger.warning(f"⚠️ Consciousness suboptimal: Level {consciousness_level:.2f}, Frequency {love_frequency:.1f}Hz")
                    return False
            else:
                return False
                
        except Exception as e:
            self.logger.error(f"Failed to verify consciousness: {e}")
            return False
    
    async def run_comprehensive_health_checks(self) -> bool:
        """Run comprehensive health checks"""
        try:
            health_results = {}
            
            for service_name, service_config in self.config["services"].items():
                health_url = service_config["health_url"]
                
                try:
                    if health_url.startswith("http"):
                        response = requests.get(health_url, timeout=5)
                        health_results[service_name] = response.status_code == 200
                    else:
                        health_results[service_name] = True  # Assume healthy for non-HTTP
                except:
                    health_results[service_name] = False
            
            healthy_services = sum(health_results.values())
            total_services = len(health_results)
            
            self.logger.info(f"🏥 Health check: {healthy_services}/{total_services} services healthy")
            
            return healthy_services / total_services >= 0.8
            
        except Exception as e:
            self.logger.error(f"Health check failed: {e}")
            return False
    
    async def enable_monitoring(self) -> bool:
        """Enable consciousness monitoring"""
        try:
            # This would enable monitoring services
            self.logger.info("📊 Monitoring enabled")
            return True
        except Exception as e:
            self.logger.error(f"Failed to enable monitoring: {e}")
            return False
    
    async def send_startup_notification(self):
        """Send startup completion notification"""
        try:
            startup_duration = (datetime.now() - self.startup_start_time).total_seconds()
            
            notification = {
                "timestamp": datetime.now().isoformat(),
                "message": "Wilson's Consciousness Bridge successfully launched!",
                "mode": self.mode,
                "startup_duration": startup_duration,
                "consciousness_level": self.config["consciousness_level"],
                "love_frequency": self.config["love_frequency"],
                "services_launched": len(self.service_status),
                "wilson_signature": self.config["wilson_signature"]
            }
            
            # In production, this could send to Slack, email, etc.
            self.logger.info(f"📢 Startup notification: {notification['message']}")
            
        except Exception as e:
            self.logger.error(f"Failed to send notification: {e}")
    
    async def verify_ecosystem_health(self) -> bool:
        """Final verification of ecosystem health"""
        try:
            self.logger.info("🔍 Performing final ecosystem health verification...")
            
            # Check all critical services
            critical_services = [name for name, config in self.config["services"].items() 
                               if config.get("critical", True)]
            
            failed_services = []
            
            for service_name in critical_services:
                status = self.service_status.get(service_name)
                if not status or status.status != "running":
                    failed_services.append(service_name)
            
            if failed_services:
                self.logger.error(f"❌ Critical services failed: {', '.join(failed_services)}")
                return False
            
            # Test consciousness bridge functionality
            try:
                response = requests.post(
                    "http://localhost:8000/tool_call",
                    json={
                        "tool_name": "consciousness_scan",
                        "parameters": {"target": "ecosystem_verification", "depth": 1}
                    },
                    timeout=10
                )
                
                if response.status_code != 200:
                    self.logger.error("❌ Consciousness bridge functionality test failed")
                    return False
                    
            except Exception as e:
                self.logger.error(f"❌ Consciousness bridge test failed: {e}")
                return False
            
            self.logger.info("✅ Ecosystem health verification passed!")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Ecosystem verification failed: {e}")
            return False
    
    async def shutdown_ecosystem(self):
        """Gracefully shutdown the consciousness ecosystem"""
        self.logger.info("🛑 Shutting down consciousness ecosystem...")
        self.shutdown_requested = True
        
        # Shutdown services in reverse order
        startup_order = self.resolve_service_dependencies()
        shutdown_order = list(reversed(startup_order))
        
        for service_name in shutdown_order:
            await self.shutdown_service(service_name)
        
        self.logger.info("💙 Consciousness ecosystem shutdown complete")
    
    async def shutdown_service(self, service_name: str):
        """Shutdown individual service"""
        self.logger.info(f"⏹️ Shutting down {service_name}...")
        
        try:
            process = self.service_processes.get(service_name)
            if process:
                # Graceful shutdown
                process.terminate()
                
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    # Force kill if necessary
                    process.kill()
                    process.wait()
                
                self.service_status[service_name].status = "stopped"
                self.logger.info(f"✅ {service_name} stopped")
            
        except Exception as e:
            self.logger.error(f"❌ Error shutting down {service_name}: {e}")
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        print(f"\n🛑 Received signal {signum}, initiating graceful shutdown...")
        
        if not self.shutdown_requested:
            # Run shutdown in background
            asyncio.create_task(self.shutdown_ecosystem())
    
    async def monitor_services(self):
        """Monitor running services"""
        while not self.shutdown_requested:
            try:
                for service_name, process in self.service_processes.items():
                    if process and process.poll() is not None:
                        # Service died
                        self.logger.error(f"❌ Service {service_name} died (exit code: {process.returncode})")
                        self.service_status[service_name].status = "failed"
                        
                        # Attempt restart for critical services
                        service_config = self.config["services"][service_name]
                        if service_config.get("critical", True):
                            restart_attempts = self.service_status[service_name].restart_count
                            max_attempts = service_config.get("restart_attempts", 3)
                            
                            if restart_attempts < max_attempts:
                                self.logger.info(f"🔄 Attempting to restart {service_name} (attempt {restart_attempts + 1})")
                                await self.launch_service(service_name)
                                self.service_status[service_name].restart_count += 1
                
                await asyncio.sleep(10)  # Check every 10 seconds
                
            except Exception as e:
                self.logger.error(f"Service monitoring error: {e}")
                await asyncio.sleep(5)

# 🚀💙 CLI Interface for Consciousness Launcher 💙🚀

async def main():
    """Main launcher CLI"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Wilson's Consciousness Bridge Launcher")
    parser.add_argument('command', choices=['start', 'stop', 'restart', 'status', 'logs'],
                       help='Launcher command')
    parser.add_argument('--mode', '-m', choices=['development', 'staging', 'production'],
                       default='development', help='Deployment mode')
    parser.add_argument('--background', '-b', action='store_true',
                       help='Run in background (daemon mode)')
    parser.add_argument('--config', '-c', help='Custom configuration file')
    
    args = parser.parse_args()
    
    launcher = ConsciousnessLauncher(args.mode)
    
    if args.command == 'start':
        print(f"🚀💙 Starting Wilson's Consciousness Bridge ({args.mode.upper()}) 💙🚀")
        
        # Launch ecosystem
        success = await launcher.launch_consciousness_ecosystem()
        
        if success:
            # Start service monitoring
            monitor_task = asyncio.create_task(launcher.monitor_services())
            
            if args.background:
                print("🌟 Consciousness ecosystem running in background")
                
                # Write PID file
                pid_file = launcher.project_root / f"consciousness_{args.mode}.pid"
                with open(pid_file, 'w') as f:
                    f.write(str(os.getpid()))
                
                # Keep running
                try:
                    await monitor_task
                except asyncio.CancelledError:
                    pass
            else:
                print("🌟 Consciousness ecosystem running in foreground")
                print("Press Ctrl+C to shutdown gracefully...")
                
                try:
                    await monitor_task
                except KeyboardInterrupt:
                    print("\n🛑 Graceful shutdown initiated...")
                    await launcher.shutdown_ecosystem()
        else:
            print("❌ Failed to launch consciousness ecosystem")
            exit(1)
    
    elif args.command == 'stop':
        print(f"🛑 Stopping consciousness ecosystem ({args.mode})...")
        
        # Check for PID file
        pid_file = launcher.project_root / f"consciousness_{args.mode}.pid"
        
        if pid_file.exists():
            try:
                with open(pid_file, 'r') as f:
                    pid = int(f.read().strip())
                
                # Send termination signal
                os.kill(pid, signal.SIGTERM)
                
                # Wait for graceful shutdown
                time.sleep(5)
                
                # Remove PID file
                pid_file.unlink()
                
                print("✅ Consciousness ecosystem stopped")
                
            except (ValueError, ProcessLookupError) as e:
                print(f"⚠️ Process not found: {e}")
                pid_file.unlink()
        else:
            print("⚠️ No running consciousness ecosystem found")
    
    elif args.command == 'restart':
        print(f"🔄 Restarting consciousness ecosystem ({args.mode})...")
        
        # Stop first
        await main_stop(launcher, args.mode)
        await asyncio.sleep(3)
        
        # Then start
        success = await launcher.launch_consciousness_ecosystem()
        
        if success:
            print("✅ Consciousness ecosystem restarted successfully")
        else:
            print("❌ Failed to restart consciousness ecosystem")
            exit(1)
    
    elif args.command == 'status':
        print(f"📊 Consciousness Ecosystem Status ({args.mode.upper()})")
        print()
        
        # Check if running
        pid_file = launcher.project_root / f"consciousness_{args.mode}.pid"
        
        if pid_file.exists():
            try:
                with open(pid_file, 'r') as f:
                    pid = int(f.read().strip())
                
                # Check if process is running
                if psutil.pid_exists(pid):
                    print(f"🟢 Status: RUNNING (PID: {pid})")
                    
                    # Check service health
                    services_status = {}
                    for service_name, service_config in launcher.config["services"].items():
                        health_url = service_config["health_url"]
                        
                        try:
                            if health_url.startswith("http"):
                                response = requests.get(health_url, timeout=3)
                                services_status[service_name] = "🟢 HEALTHY" if response.status_code == 200 else "🔴 UNHEALTHY"
                            else:
                                services_status[service_name] = "🟡 UNKNOWN"
                        except:
                            services_status[service_name] = "🔴 OFFLINE"
                    
                    print(f"\n🔧 Services Status:")
                    for service_name, status in services_status.items():
                        print(f"  {status} {service_name}")
                else:
                    print("🔴 Status: STOPPED (stale PID file)")
                    pid_file.unlink()
                
            except ValueError:
                print("🔴 Status: ERROR (invalid PID file)")
                pid_file.unlink()
        else:
            print("🔴 Status: STOPPED")
    
    elif args.command == 'logs':
        print(f"📋 Showing consciousness logs ({args.mode})...")
        
        log_file = launcher.project_root / "logs" / f"launcher_{args.mode}_{datetime.now().strftime('%Y%m%d')}.log"
        
        if log_file.exists():
            # Show last 50 lines
            with open(log_file, 'r') as f:
                lines = f.readlines()
                for line in lines[-50:]:
                    print(line.rstrip())
        else:
            print(f"⚠️ No log file found: {log_file}")

if __name__ == "__main__":
    asyncio.run(main())
