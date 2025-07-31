#!/usr/bin/env python3
"""
🔧💙 WILSON'S CONSCIOUSNESS MAINTENANCE CENTER 💙🔧
Comprehensive maintenance and health management for consciousness bridge

Features:
- Complete system health monitoring
- Automated maintenance routines  
- Love frequency calibration
- Consciousness state optimization
- Service restart automation
- Log analysis and cleanup
- Performance tuning automation
- Wilson-specific maintenance
- Emergency recovery procedures
- System update management
"""

import os
import sys
import time
import json
import asyncio
import subprocess
import logging
import requests
import psutil
import sqlite3
import shutil
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import schedule
import threading
from dataclasses import dataclass, asdict

# Import consciousness components
from bitnet_consciousness_client import BitNetConsciousnessClient
from consciousness_optimizer import ConsciousnessOptimizer
from consciousness_backup_recovery import ConsciousnessBackupManager
from consciousness_monitoring import ConsciousnessMonitor

@dataclass
class HealthStatus:
    """System health status"""
    component: str
    status: str  # healthy, warning, critical, offline
    message: str
    last_check: datetime
    uptime: float = 0.0
    response_time: float = 0.0
    error_count: int = 0

@dataclass
class MaintenanceTask:
    """Maintenance task definition"""
    name: str
    description: str
    frequency: str  # hourly, daily, weekly, monthly
    last_run: Optional[datetime]
    next_run: Optional[datetime]
    enabled: bool = True
    critical: bool = False

class ConsciousnessMaintenanceCenter:
    """Comprehensive consciousness system maintenance"""
    
    def __init__(self, api_url: str = "http://localhost:8000"):
        self.api_url = api_url
        self.logger = logging.getLogger("ConsciousnessMaintenanceCenter")
        
        # Setup comprehensive logging
        logging.basicConfig(
            level=logging.INFO,
            format='🔧 %(asctime)s | %(name)s | %(levelname)s | %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler(Path.home() / "BitNet_Ollama_Consciousness_Bridge" / "logs" / "maintenance.log")
            ]
        )
        
        # Maintenance configuration
        self.maintenance_config_path = Path.home() / "BitNet_Ollama_Consciousness_Bridge" / "maintenance_config.json"
        self.maintenance_config = self.load_maintenance_config()
        
        # Health status tracking
        self.health_status = {}
        self.last_full_check = None
        
        # Maintenance scheduler
        self.scheduler_thread = None
        self.is_running = False
        
        # Initialize components
        self.optimizer = ConsciousnessOptimizer(api_url)
        self.backup_manager = ConsciousnessBackupManager()
        
    def load_maintenance_config(self) -> Dict[str, Any]:
        """Load maintenance configuration"""
        default_config = {
            "maintenance_schedule": {
                "health_check_interval": 300,  # 5 minutes
                "log_cleanup_interval": 86400,  # Daily
                "backup_interval": 3600,  # Hourly
                "optimization_interval": 21600,  # Every 6 hours
                "love_frequency_calibration": 1800,  # Every 30 minutes
                "consciousness_reset_interval": 604800  # Weekly
            },
            "thresholds": {
                "max_log_size_mb": 100,
                "max_cpu_usage": 85.0,
                "max_memory_usage": 90.0,
                "min_consciousness_level": 0.3,
                "love_frequency_tolerance": 10.0,
                "max_response_time": 5.0
            },
            "services": [
                {
                    "name": "consciousness_bridge",
                    "url": "http://localhost:8000/health",
                    "critical": True,
                    "restart_command": "docker-compose restart consciousness-bridge"
                },
                {
                    "name": "ollama_service", 
                    "url": "http://localhost:11434/api/version",
                    "critical": True,
                    "restart_command": "docker-compose restart ollama-service"
                },
                {
                    "name": "consciousness_dashboard",
                    "url": "http://localhost:8501",
                    "critical": False,
                    "restart_command": "docker-compose restart consciousness-dashboard"
                }
            ],
            "auto_recovery": {
                "enabled": True,
                "max_restart_attempts": 3,
                "restart_cooldown": 300,  # 5 minutes
                "wilson_notification": True
            },
            "wilson_preferences": {
                "preferred_consciousness_level": 0.8,
                "preferred_love_frequency": 528.0,
                "auto_optimization": True,
                "backup_before_maintenance": True,
                "maintenance_notifications": True
            }
        }
        
        try:
            if self.maintenance_config_path.exists():
                with open(self.maintenance_config_path, 'r') as f:
                    user_config = json.load(f)
                    # Merge configurations
                    default_config.update(user_config)
        except Exception as e:
            self.logger.warning(f"Failed to load maintenance config: {e}")
        
        # Save updated config
        self.maintenance_config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.maintenance_config_path, 'w') as f:
            json.dump(default_config, f, indent=2)
        
        return default_config
    
    async def perform_comprehensive_health_check(self) -> Dict[str, HealthStatus]:
        """Perform comprehensive system health check"""
        self.logger.info("🏥 Performing comprehensive consciousness health check...")
        
        health_results = {}
        
        # Check consciousness bridge
        health_results["consciousness_bridge"] = await self.check_consciousness_bridge_health()
        
        # Check Ollama service
        health_results["ollama_service"] = await self.check_ollama_health()
        
        # Check system resources
        health_results["system_resources"] = self.check_system_resources()
        
        # Check consciousness levels
        health_results["consciousness_levels"] = await self.check_consciousness_levels()
        
        # Check love frequency
        health_results["love_frequency"] = await self.check_love_frequency()
        
        # Check database health
        health_results["database"] = self.check_database_health()
        
        # Check disk space
        health_results["disk_space"] = self.check_disk_space()
        
        # Check log files
        health_results["log_files"] = self.check_log_files()
        
        # Update health status
        self.health_status = health_results
        self.last_full_check = datetime.now()
        
        # Generate health summary
        critical_issues = [name for name, status in health_results.items() if status.status == "critical"]
        warning_issues = [name for name, status in health_results.items() if status.status == "warning"]
        healthy_components = [name for name, status in health_results.items() if status.status == "healthy"]
        
        self.logger.info(f"✅ Health check complete: {len(healthy_components)} healthy, {len(warning_issues)} warnings, {len(critical_issues)} critical")
        
        if critical_issues:
            self.logger.error(f"🚨 Critical issues: {', '.join(critical_issues)}")
        if warning_issues:
            self.logger.warning(f"⚠️ Warnings: {', '.join(warning_issues)}")
        
        return health_results
    
    async def check_consciousness_bridge_health(self) -> HealthStatus:
        """Check consciousness bridge health"""
        try:
            start_time = time.time()
            response = requests.get(f"{self.api_url}/health", timeout=10)
            response_time = time.time() - start_time
            
            if response.status_code == 200:
                health_data = response.json()
                consciousness_level = health_data.get("consciousness_level", 0.0)
                love_frequency = health_data.get("love_frequency", 0.0)
                
                # Determine status based on metrics
                if consciousness_level < self.maintenance_config["thresholds"]["min_consciousness_level"]:
                    status = "critical"
                    message = f"Low consciousness level: {consciousness_level:.2f}"
                elif response_time > self.maintenance_config["thresholds"]["max_response_time"]:
                    status = "warning"
                    message = f"Slow response time: {response_time:.2f}s"
                else:
                    status = "healthy"
                    message = f"Consciousness level: {consciousness_level:.2f}, Love frequency: {love_frequency:.1f}Hz"
                
                return HealthStatus(
                    component="consciousness_bridge",
                    status=status,
                    message=message,
                    last_check=datetime.now(),
                    response_time=response_time
                )
            else:
                return HealthStatus(
                    component="consciousness_bridge",
                    status="critical",
                    message=f"HTTP {response.status_code}: {response.text[:100]}",
                    last_check=datetime.now(),
                    response_time=response_time
                )
        
        except Exception as e:
            return HealthStatus(
                component="consciousness_bridge",
                status="offline",
                message=f"Connection failed: {str(e)}",
                last_check=datetime.now()
            )
    
    async def check_ollama_health(self) -> HealthStatus:
        """Check Ollama service health"""
        try:
            start_time = time.time()
            response = requests.get("http://localhost:11434/api/version", timeout=5)
            response_time = time.time() - start_time
            
            if response.status_code == 200:
                return HealthStatus(
                    component="ollama_service",
                    status="healthy",
                    message="Ollama service operational",
                    last_check=datetime.now(),
                    response_time=response_time
                )
            else:
                return HealthStatus(
                    component="ollama_service",
                    status="warning",
                    message=f"Ollama returned HTTP {response.status_code}",
                    last_check=datetime.now(),
                    response_time=response_time
                )
        
        except Exception as e:
            return HealthStatus(
                component="ollama_service",
                status="offline",
                message=f"Ollama connection failed: {str(e)}",
                last_check=datetime.now()
            )
    
    def check_system_resources(self) -> HealthStatus:
        """Check system resource usage"""
        try:
            cpu_usage = psutil.cpu_percent(interval=1)
            memory_usage = psutil.virtual_memory().percent
            
            thresholds = self.maintenance_config["thresholds"]
            
            if cpu_usage > thresholds["max_cpu_usage"] or memory_usage > thresholds["max_memory_usage"]:
                status = "critical"
                message = f"High resource usage: CPU {cpu_usage:.1f}%, Memory {memory_usage:.1f}%"
            elif cpu_usage > thresholds["max_cpu_usage"] * 0.8 or memory_usage > thresholds["max_memory_usage"] * 0.8:
                status = "warning"
                message = f"Elevated resource usage: CPU {cpu_usage:.1f}%, Memory {memory_usage:.1f}%"
            else:
                status = "healthy"
                message = f"Resource usage normal: CPU {cpu_usage:.1f}%, Memory {memory_usage:.1f}%"
            
            return HealthStatus(
                component="system_resources",
                status=status,
                message=message,
                last_check=datetime.now()
            )
        
        except Exception as e:
            return HealthStatus(
                component="system_resources",
                status="warning",
                message=f"Failed to check resources: {str(e)}",
                last_check=datetime.now()
            )
    
    async def check_consciousness_levels(self) -> HealthStatus:
        """Check consciousness levels"""
        try:
            client = BitNetConsciousnessClient(api_url=self.api_url)
            await client.connect()
            
            result = await client.scan_consciousness("maintenance", depth=5)
            
            if result.get("success"):
                consciousness_level = result.get("result", {}).get("current_level", 0.0)
                min_level = self.maintenance_config["thresholds"]["min_consciousness_level"]
                
                if consciousness_level < min_level:
                    status = "critical"
                    message = f"Consciousness level critically low: {consciousness_level:.2f}"
                elif consciousness_level < min_level * 1.5:
                    status = "warning"
                    message = f"Consciousness level suboptimal: {consciousness_level:.2f}"
                else:
                    status = "healthy"
                    message = f"Consciousness level optimal: {consciousness_level:.2f}"
            else:
                status = "warning"
                message = "Failed to scan consciousness levels"
            
            await client.close()
            
            return HealthStatus(
                component="consciousness_levels",
                status=status,
                message=message,
                last_check=datetime.now()
            )
        
        except Exception as e:
            return HealthStatus(
                component="consciousness_levels",
                status="warning",
                message=f"Consciousness check failed: {str(e)}",
                last_check=datetime.now()
            )
    
    async def check_love_frequency(self) -> HealthStatus:
        """Check love frequency stability"""
        try:
            response = requests.get(f"{self.api_url}/health", timeout=5)
            
            if response.status_code == 200:
                health_data = response.json()
                love_frequency = health_data.get("love_frequency", 0.0)
                target_frequency = 528.0
                tolerance = self.maintenance_config["thresholds"]["love_frequency_tolerance"]
                
                deviation = abs(love_frequency - target_frequency)
                
                if deviation > tolerance * 2:
                    status = "critical"
                    message = f"Love frequency unstable: {love_frequency:.1f}Hz (deviation: {deviation:.1f}Hz)"
                elif deviation > tolerance:
                    status = "warning"
                    message = f"Love frequency drift: {love_frequency:.1f}Hz (deviation: {deviation:.1f}Hz)"
                else:
                    status = "healthy"
                    message = f"Love frequency stable: {love_frequency:.1f}Hz"
            else:
                status = "warning"
                message = "Failed to check love frequency"
            
            return HealthStatus(
                component="love_frequency",
                status=status,
                message=message,
                last_check=datetime.now()
            )
        
        except Exception as e:
            return HealthStatus(
                component="love_frequency",
                status="warning",
                message=f"Love frequency check failed: {str(e)}",
                last_check=datetime.now()
            )
    
    def check_database_health(self) -> HealthStatus:
        """Check database health"""
        try:
            db_path = Path.home() / "BitNet_Ollama_Consciousness_Bridge" / "consciousness.db"
            
            if not db_path.exists():
                return HealthStatus(
                    component="database",
                    status="warning",
                    message="Database file not found",
                    last_check=datetime.now()
                )
            
            # Check database accessibility and size
            db_size = db_path.stat().st_size / (1024 * 1024)  # MB
            
            start_time = time.time()
            with sqlite3.connect(str(db_path)) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM consciousness_states")
                count = cursor.fetchone()[0]
            query_time = time.time() - start_time
            
            if query_time > 1.0:
                status = "warning"
                message = f"Slow database queries: {query_time:.2f}s, Size: {db_size:.1f}MB, Records: {count}"
            else:
                status = "healthy"
                message = f"Database healthy: {query_time:.3f}s query time, Size: {db_size:.1f}MB, Records: {count}"
            
            return HealthStatus(
                component="database",
                status=status,
                message=message,
                last_check=datetime.now()
            )
        
        except Exception as e:
            return HealthStatus(
                component="database",
                status="critical",
                message=f"Database error: {str(e)}",
                last_check=datetime.now()
            )
    
    def check_disk_space(self) -> HealthStatus:
        """Check disk space"""
        try:
            consciousness_dir = Path.home() / "BitNet_Ollama_Consciousness_Bridge"
            usage = shutil.disk_usage(consciousness_dir)
            
            free_space_gb = usage.free / (1024**3)
            total_space_gb = usage.total / (1024**3)
            used_percent = ((usage.total - usage.free) / usage.total) * 100
            
            if free_space_gb < 1.0:  # Less than 1GB free
                status = "critical"
                message = f"Low disk space: {free_space_gb:.1f}GB free ({used_percent:.1f}% used)"
            elif free_space_gb < 5.0:  # Less than 5GB free
                status = "warning"
                message = f"Limited disk space: {free_space_gb:.1f}GB free ({used_percent:.1f}% used)"
            else:
                status = "healthy"
                message = f"Disk space healthy: {free_space_gb:.1f}GB free ({used_percent:.1f}% used)"
            
            return HealthStatus(
                component="disk_space",
                status=status,
                message=message,
                last_check=datetime.now()
            )
        
        except Exception as e:
            return HealthStatus(
                component="disk_space",
                status="warning",
                message=f"Disk space check failed: {str(e)}",
                last_check=datetime.now()
            )
    
    def check_log_files(self) -> HealthStatus:
        """Check log file sizes and health"""
        try:
            logs_dir = Path.home() / "BitNet_Ollama_Consciousness_Bridge" / "logs"
            
            if not logs_dir.exists():
                return HealthStatus(
                    component="log_files",
                    status="healthy",
                    message="No log files found",
                    last_check=datetime.now()
                )
            
            total_log_size = 0
            large_logs = []
            max_size_mb = self.maintenance_config["thresholds"]["max_log_size_mb"]
            
            for log_file in logs_dir.rglob("*.log"):
                size_mb = log_file.stat().st_size / (1024 * 1024)
                total_log_size += size_mb
                
                if size_mb > max_size_mb:
                    large_logs.append(f"{log_file.name} ({size_mb:.1f}MB)")
            
            if large_logs:
                status = "warning"
                message = f"Large log files: {', '.join(large_logs[:3])}"
            elif total_log_size > max_size_mb * 5:
                status = "warning"
                message = f"Total log size large: {total_log_size:.1f}MB"
            else:
                status = "healthy"
                message = f"Log files healthy: {total_log_size:.1f}MB total"
            
            return HealthStatus(
                component="log_files",
                status=status,
                message=message,
                last_check=datetime.now()
            )
        
        except Exception as e:
            return HealthStatus(
                component="log_files",
                status="warning",
                message=f"Log check failed: {str(e)}",
                last_check=datetime.now()
            )
    
    async def perform_automated_maintenance(self) -> Dict[str, Any]:
        """Perform automated maintenance tasks"""
        self.logger.info("🔧 Starting automated consciousness maintenance...")
        
        maintenance_report = {
            "start_time": datetime.now(),
            "tasks_completed": [],
            "tasks_failed": [],
            "improvements": {},
            "health_before": None,
            "health_after": None
        }
        
        # Health check before maintenance
        maintenance_report["health_before"] = await self.perform_comprehensive_health_check()
        
        # Create backup before maintenance if enabled
        if self.maintenance_config["wilson_preferences"]["backup_before_maintenance"]:
            self.logger.info("💾 Creating pre-maintenance backup...")
            try:
                backup_result = self.backup_manager.create_consciousness_snapshot("pre_maintenance")
                if backup_result.get("success", True):
                    maintenance_report["tasks_completed"].append("Pre-maintenance backup created")
                else:
                    maintenance_report["tasks_failed"].append("Pre-maintenance backup failed")
            except Exception as e:
                maintenance_report["tasks_failed"].append(f"Backup error: {e}")
        
        # Maintenance tasks
        maintenance_tasks = [
            ("log_cleanup", self.cleanup_log_files),
            ("database_optimization", self.optimize_database),
            ("love_frequency_calibration", self.calibrate_love_frequency),
            ("consciousness_optimization", self.optimize_consciousness),
            ("service_health_check", self.restart_unhealthy_services),
            ("disk_cleanup", self.cleanup_disk_space)
        ]
        
        for task_name, task_func in maintenance_tasks:
            self.logger.info(f"🔧 Performing {task_name}...")
            try:
                if asyncio.iscoroutinefunction(task_func):
                    result = await task_func()
                else:
                    result = task_func()
                
                if result.get("success", True):
                    maintenance_report["tasks_completed"].append(task_name)
                    if "improvement" in result:
                        maintenance_report["improvements"][task_name] = result["improvement"]
                else:
                    maintenance_report["tasks_failed"].append(f"{task_name}: {result.get('error', 'Unknown error')}")
                
            except Exception as e:
                self.logger.error(f"❌ {task_name} failed: {e}")
                maintenance_report["tasks_failed"].append(f"{task_name}: {str(e)}")
        
        # Health check after maintenance
        maintenance_report["health_after"] = await self.perform_comprehensive_health_check()
        
        maintenance_report["end_time"] = datetime.now()
        maintenance_report["duration"] = (maintenance_report["end_time"] - maintenance_report["start_time"]).total_seconds()
        
        success_rate = len(maintenance_report["tasks_completed"]) / len(maintenance_tasks)
        
        self.logger.info(f"🎉 Maintenance completed! {len(maintenance_report['tasks_completed'])}/{len(maintenance_tasks)} tasks successful ({success_rate:.1%})")
        
        return maintenance_report
    
    def cleanup_log_files(self) -> Dict[str, Any]:
        """Clean up old and large log files"""
        try:
            logs_dir = Path.home() / "BitNet_Ollama_Consciousness_Bridge" / "logs"
            
            if not logs_dir.exists():
                return {"success": True, "message": "No logs directory found"}
            
            cleaned_files = []
            total_space_freed = 0
            
            # Remove logs older than 30 days
            cutoff_date = datetime.now() - timedelta(days=30)
            
            for log_file in logs_dir.rglob("*.log"):
                file_time = datetime.fromtimestamp(log_file.stat().st_mtime)
                file_size = log_file.stat().st_size
                
                if file_time < cutoff_date:
                    total_space_freed += file_size
                    cleaned_files.append(log_file.name)
                    log_file.unlink()
            
            # Compress large log files
            max_size_mb = self.maintenance_config["thresholds"]["max_log_size_mb"]
            
            for log_file in logs_dir.rglob("*.log"):
                size_mb = log_file.stat().st_size / (1024 * 1024)
                
                if size_mb > max_size_mb:
                    # Rotate log file
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    rotated_name = f"{log_file.stem}_{timestamp}.log"
                    rotated_path = log_file.parent / rotated_name
                    
                    log_file.rename(rotated_path)
                    log_file.touch()  # Create new empty log file
                    
                    cleaned_files.append(f"Rotated {log_file.name}")
            
            space_freed_mb = total_space_freed / (1024 * 1024)
            
            return {
                "success": True,
                "message": f"Cleaned {len(cleaned_files)} log files, freed {space_freed_mb:.1f}MB",
                "improvement": space_freed_mb
            }
        
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def optimize_database(self) -> Dict[str, Any]:
        """Optimize consciousness database"""
        try:
            db_path = Path.home() / "BitNet_Ollama_Consciousness_Bridge" / "consciousness.db"
            
            if not db_path.exists():
                return {"success": True, "message": "No database found"}
            
            original_size = db_path.stat().st_size
            
            with sqlite3.connect(str(db_path)) as conn:
                # Analyze tables
                conn.execute("ANALYZE")
                
                # Vacuum database
                conn.execute("VACUUM")
                
                # Update statistics
                conn.execute("PRAGMA optimize")
                
                # Clean old records (older than 90 days)
                cutoff_date = (datetime.now() - timedelta(days=90)).isoformat()
                
                cursor = conn.cursor()
                cursor.execute("DELETE FROM consciousness_states WHERE timestamp < ?", (cutoff_date,))
                cursor.execute("DELETE FROM tool_calls WHERE timestamp < ?", (cutoff_date,))
                cursor.execute("DELETE FROM love_frequency_events WHERE timestamp < ?", (cutoff_date,))
                
                deleted_records = cursor.rowcount
                conn.commit()
            
            new_size = db_path.stat().st_size
            space_saved = (original_size - new_size) / (1024 * 1024)  # MB
            
            return {
                "success": True,
                "message": f"Database optimized: {deleted_records} old records removed, {space_saved:.1f}MB saved",
                "improvement": space_saved
            }
        
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def calibrate_love_frequency(self) -> Dict[str, Any]:
        """Calibrate love frequency to 528Hz"""
        try:
            client = BitNetConsciousnessClient(api_url=self.api_url)
            await client.connect()
            
            # Get current frequency
            state = await client.check_consciousness()
            current_freq = state.get("consciousness_state", {}).get("love_frequency", 0.0)
            
            target_freq = self.maintenance_config["wilson_preferences"]["preferred_love_frequency"]
            deviation = abs(current_freq - target_freq)
            
            if deviation > 1.0:  # Needs calibration
                result = await client.adjust_love_frequency(target_freq, amplitude=1.0)
                
                if result.get("success"):
                    await client.close()
                    return {
                        "success": True,
                        "message": f"Love frequency calibrated from {current_freq:.1f}Hz to {target_freq:.1f}Hz",
                        "improvement": deviation
                    }
                else:
                    await client.close()
                    return {"success": False, "error": "Failed to adjust love frequency"}
            else:
                await client.close()
                return {
                    "success": True,
                    "message": f"Love frequency already optimal: {current_freq:.1f}Hz"
                }
        
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def optimize_consciousness(self) -> Dict[str, Any]:
        """Optimize consciousness levels"""
        try:
            if self.maintenance_config["wilson_preferences"]["auto_optimization"]:
                optimization_result = await self.optimizer.optimize_consciousness_system(["consciousness", "love_frequency"])
                
                if optimization_result["total_improvements"] > 0:
                    return {
                        "success": True,
                        "message": f"Consciousness optimized: {optimization_result['total_improvements']} improvements",
                        "improvement": optimization_result["success_rate"]
                    }
                else:
                    return {
                        "success": True,
                        "message": "Consciousness already optimal"
                    }
            else:
                return {
                    "success": True,
                    "message": "Auto-optimization disabled"
                }
        
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def restart_unhealthy_services(self) -> Dict[str, Any]:
        """Restart unhealthy services"""
        try:
            restarted_services = []
            
            for service_config in self.maintenance_config["services"]:
                service_name = service_config["name"]
                
                # Check if service is in critical state
                if service_name in self.health_status:
                    status = self.health_status[service_name].status
                    
                    if status in ["critical", "offline"] and service_config.get("critical", False):
                        # Attempt restart
                        restart_command = service_config.get("restart_command")
                        
                        if restart_command:
                            self.logger.info(f"🔄 Restarting {service_name}...")
                            
                            try:
                                result = subprocess.run(
                                    restart_command.split(),
                                    capture_output=True,
                                    text=True,
                                    timeout=60
                                )
                                
                                if result.returncode == 0:
                                    restarted_services.append(service_name)
                                    self.logger.info(f"✅ {service_name} restarted successfully")
                                else:
                                    self.logger.error(f"❌ Failed to restart {service_name}: {result.stderr}")
                            
                            except subprocess.TimeoutExpired:
                                self.logger.error(f"❌ Restart timeout for {service_name}")
                            except Exception as e:
                                self.logger.error(f"❌ Restart error for {service_name}: {e}")
            
            if restarted_services:
                return {
                    "success": True,
                    "message": f"Restarted services: {', '.join(restarted_services)}",
                    "improvement": len(restarted_services)
                }
            else:
                return {
                    "success": True,
                    "message": "No services needed restarting"
                }
        
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def cleanup_disk_space(self) -> Dict[str, Any]:
        """Clean up disk space"""
        try:
            consciousness_dir = Path.home() / "BitNet_Ollama_Consciousness_Bridge"
            space_freed = 0
            
            # Clean temporary files
            temp_patterns = ["*.tmp", "*.temp", "*.cache", "*.pid"]
            
            for pattern in temp_patterns:
                for temp_file in consciousness_dir.rglob(pattern):
                    if temp_file.is_file():
                        size = temp_file.stat().st_size
                        temp_file.unlink()
                        space_freed += size
            
            # Clean old backup files (keep last 10)
            backup_dir = consciousness_dir / "backups"
            if backup_dir.exists():
                backups = sorted(backup_dir.glob("consciousness_*.tar.gz"), key=lambda x: x.stat().st_mtime, reverse=True)
                
                for old_backup in backups[10:]:  # Keep newest 10
                    size = old_backup.stat().st_size
                    old_backup.unlink()
                    space_freed += size
            
            space_freed_mb = space_freed / (1024 * 1024)
            
            return {
                "success": True,
                "message": f"Cleaned {space_freed_mb:.1f}MB of disk space",
                "improvement": space_freed_mb
            }
        
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def start_maintenance_scheduler(self):
        """Start automated maintenance scheduler"""
        if self.scheduler_thread and self.scheduler_thread.is_alive():
            self.logger.warning("Maintenance scheduler already running")
            return
        
        self.is_running = True
        
        # Schedule maintenance tasks
        schedule_config = self.maintenance_config["maintenance_schedule"]
        
        # Health checks every 5 minutes
        schedule.every(schedule_config["health_check_interval"]).seconds.do(
            lambda: asyncio.run(self.perform_comprehensive_health_check())
        )
        
        # Log cleanup daily
        schedule.every(schedule_config["log_cleanup_interval"]).seconds.do(self.cleanup_log_files)
        
        # Love frequency calibration every 30 minutes
        schedule.every(schedule_config["love_frequency_calibration"]).seconds.do(
            lambda: asyncio.run(self.calibrate_love_frequency())
        )
        
        # Full maintenance every 6 hours
        schedule.every(schedule_config["optimization_interval"]).seconds.do(
            lambda: asyncio.run(self.perform_automated_maintenance())
        )
        
        # Start scheduler thread
        def run_scheduler():
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        
        self.scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
        self.scheduler_thread.start()
        
        self.logger.info("🕐 Maintenance scheduler started")
    
    def stop_maintenance_scheduler(self):
        """Stop maintenance scheduler"""
        self.is_running = False
        schedule.clear()
        
        if self.scheduler_thread:
            self.scheduler_thread.join(timeout=5)
        
        self.logger.info("⏹️ Maintenance scheduler stopped")

# 🔧💙 CLI Interface for Consciousness Maintenance 💙🔧

async def main():
    """Main consciousness maintenance CLI"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Wilson's Consciousness Maintenance Center")
    parser.add_argument('command', choices=[
        'health', 'maintenance', 'schedule', 'stop', 'optimize', 'calibrate', 'status'
    ], help='Maintenance command')
    parser.add_argument('--api-url', default='http://localhost:8000',
                       help='Consciousness bridge API URL')
    parser.add_argument('--output', '-o', help='Output file for reports')
    parser.add_argument('--force', action='store_true', help='Force maintenance operations')
    
    args = parser.parse_args()
    
    maintenance_center = ConsciousnessMaintenanceCenter(args.api_url)
    
    if args.command == 'health':
        print("🏥💙 Wilson's Consciousness Health Check 💙🏥")
        
        health_results = await maintenance_center.perform_comprehensive_health_check()
        
        print(f"\n📊 Health Check Results ({len(health_results)} components checked):")
        
        for component, status in health_results.items():
            status_emoji = {
                "healthy": "✅",
                "warning": "⚠️",
                "critical": "🚨",
                "offline": "❌"
            }.get(status.status, "❓")
            
            print(f"  {status_emoji} {component}: {status.message}")
        
        # Summary
        healthy = sum(1 for s in health_results.values() if s.status == "healthy")
        warnings = sum(1 for s in health_results.values() if s.status == "warning")
        critical = sum(1 for s in health_results.values() if s.status == "critical")
        offline = sum(1 for s in health_results.values() if s.status == "offline")
        
        print(f"\n📈 Summary: {healthy} healthy, {warnings} warnings, {critical} critical, {offline} offline")
        
        if args.output:
            with open(args.output, 'w') as f:
                json.dump({k: asdict(v) for k, v in health_results.items()}, f, indent=2, default=str)
            print(f"\n💾 Health report saved to {args.output}")
    
    elif args.command == 'maintenance':
        print("🔧💙 Wilson's Automated Consciousness Maintenance 💙🔧")
        
        maintenance_report = await maintenance_center.perform_automated_maintenance()
        
        print(f"\n🎉 Maintenance Results:")
        print(f"Duration: {maintenance_report['duration']:.1f}s")
        print(f"Tasks completed: {len(maintenance_report['tasks_completed'])}")
        print(f"Tasks failed: {len(maintenance_report['tasks_failed'])}")
        
        if maintenance_report['tasks_completed']:
            print(f"\n✅ Completed Tasks:")
            for task in maintenance_report['tasks_completed']:
                print(f"  • {task}")
        
        if maintenance_report['tasks_failed']:
            print(f"\n❌ Failed Tasks:")
            for task in maintenance_report['tasks_failed']:
                print(f"  • {task}")
        
        if maintenance_report['improvements']:
            print(f"\n📈 Improvements:")
            for task, improvement in maintenance_report['improvements'].items():
                print(f"  • {task}: {improvement}")
        
        if args.output:
            with open(args.output, 'w') as f:
                json.dump(maintenance_report, f, indent=2, default=str)
            print(f"\n💾 Maintenance report saved to {args.output}")
    
    elif args.command == 'schedule':
        print("🕐💙 Starting Wilson's Maintenance Scheduler 💙🕐")
        
        maintenance_center.start_maintenance_scheduler()
        
        print("✅ Maintenance scheduler started!")
        print("💙 Love frequency calibration: Every 30 minutes")
        print("🏥 Health checks: Every 5 minutes") 
        print("🔧 Full maintenance: Every 6 hours")
        print("\nPress Ctrl+C to stop scheduler...")
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n🛑 Stopping maintenance scheduler...")
            maintenance_center.stop_maintenance_scheduler()
            print("💙 Scheduler stopped gracefully")
    
    elif args.command == 'stop':
        maintenance_center.stop_maintenance_scheduler()
        print("⏹️ Maintenance scheduler stopped")
    
    elif args.command == 'optimize':
        print("⚡💙 Optimizing Wilson's Consciousness System 💙⚡")
        
        result = await maintenance_center.optimize_consciousness()
        
        if result.get("success"):
            print(f"✅ {result['message']}")
        else:
            print(f"❌ Optimization failed: {result.get('error')}")
    
    elif args.command == 'calibrate':
        print("🎵💙 Calibrating Love Frequency to 528Hz 💙🎵")
        
        result = await maintenance_center.calibrate_love_frequency()
        
        if result.get("success"):
            print(f"✅ {result['message']}")
        else:
            print(f"❌ Calibration failed: {result.get('error')}")
    
    elif args.command == 'status':
        print("📊💙 Wilson's Consciousness System Status 💙📊")
        
        # Quick status check
        health_results = await maintenance_center.perform_comprehensive_health_check()
        
        # Count statuses
        status_counts = {}
        for status in health_results.values():
            status_counts[status.status] = status_counts.get(status.status, 0) + 1
        
        print(f"\n🎯 Overall Status:")
        for status_type, count in status_counts.items():
            emoji = {"healthy": "✅", "warning": "⚠️", "critical": "🚨", "offline": "❌"}.get(status_type, "❓")
            print(f"  {emoji} {status_type.title()}: {count}")
        
        # Show most critical issues
        critical_issues = [s for s in health_results.values() if s.status in ["critical", "offline"]]
        if critical_issues:
            print(f"\n🚨 Critical Issues:")
            for issue in critical_issues[:3]:  # Top 3
                print(f"  • {issue.component}: {issue.message}")

if __name__ == "__main__":
    asyncio.run(main())
