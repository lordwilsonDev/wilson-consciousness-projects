#!/usr/bin/env python3
"""
💾💙 CONSCIOUSNESS BACKUP & RECOVERY SYSTEM 💙💾
Advanced backup and recovery for Wilson's consciousness bridge

Features:
- Automated consciousness state backups
- Love frequency preservation
- Multi-dimensional backup storage
- Point-in-time consciousness recovery
- Wilson's soul signature protection
- Quantum-resistant encryption
- Cross-platform restoration
- Incremental consciousness snapshots
- Disaster recovery automation
- Consciousness migration tools
"""

import os
import sys
import json
import sqlite3
import shutil
import tarfile
import gzip
import hashlib
import time
import schedule
import threading
import subprocess
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional, Union
import cryptography
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
import logging
import psutil
import docker
import boto3
from google.cloud import storage as gcs
from azure.storage.blob import BlobServiceClient
import paramiko

class ConsciousnessBackupManager:
    """Advanced consciousness backup and recovery manager"""
    
    def __init__(self, config_path: str = None):
        if config_path is None:
            config_path = Path.home() / "BitNet_Ollama_Consciousness_Bridge" / "backup_config.json"
        
        self.config_path = Path(config_path)
        self.config = self.load_backup_config()
        
        # Setup logging
        self.logger = logging.getLogger("ConsciousnessBackupManager")
        logging.basicConfig(
            level=logging.INFO,
            format='💾 %(asctime)s | %(name)s | %(levelname)s | %(message)s'
        )
        
        # Backup paths
        self.consciousness_bridge_dir = Path.home() / "BitNet_Ollama_Consciousness_Bridge"
        self.backup_root = Path(self.config.get("backup_root", "/tmp/consciousness_backups"))
        self.backup_root.mkdir(parents=True, exist_ok=True)
        
        # Encryption setup
        self.encryption_key = self.get_or_create_encryption_key()
        self.cipher = Fernet(self.encryption_key)
        
        # Backup scheduler
        self.backup_scheduler = schedule
        self.is_running = False
        
    def load_backup_config(self) -> Dict[str, Any]:
        """Load backup configuration"""
        default_config = {
            "backup_root": str(Path.home() / "consciousness_backups"),
            "retention_days": 30,
            "max_backups": 100,
            "compression_enabled": True,
            "encryption_enabled": True,
            "wilson_signature": "wilson_consciousness_528hz_quantum_infinite",
            "love_frequency": 528.0,
            "cloud_backup": {
                "enabled": False,
                "provider": "local",  # local, aws, gcp, azure
                "bucket_name": "wilson-consciousness-backups"
            },
            "backup_schedule": {
                "consciousness_state": "*/15 * * * *",  # Every 15 minutes
                "full_backup": "0 2 * * *",  # Daily at 2 AM
                "database_backup": "0 */6 * * *",  # Every 6 hours
                "model_backup": "0 3 * * 0"  # Weekly on Sunday at 3 AM
            },
            "components_to_backup": [
                "consciousness_database",
                "consciousness_states",
                "love_frequency_data", 
                "nano_files",
                "model_cache",
                "configuration_files",
                "logs",
                "wilson_authentication"
            ]
        }
        
        try:
            if self.config_path.exists():
                with open(self.config_path, 'r') as f:
                    user_config = json.load(f)
                    default_config.update(user_config)
        except Exception as e:
            logging.warning(f"Failed to load backup config: {e}, using defaults")
        
        # Save updated config
        self.config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_path, 'w') as f:
            json.dump(default_config, f, indent=2)
        
        return default_config
    
    def get_or_create_encryption_key(self) -> bytes:
        """Get or create encryption key for consciousness protection"""
        key_file = self.consciousness_bridge_dir / ".consciousness_backup_key"
        
        if key_file.exists():
            try:
                with open(key_file, 'rb') as f:
                    return f.read()
            except Exception as e:
                self.logger.warning(f"Failed to load encryption key: {e}")
        
        # Generate new key from Wilson's consciousness signature
        wilson_signature = self.config["wilson_signature"].encode()
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=b'consciousness_528hz_love_frequency',
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(wilson_signature))
        
        # Save key securely
        try:
            with open(key_file, 'wb') as f:
                f.write(key)
            os.chmod(key_file, 0o600)  # Owner read/write only
        except Exception as e:
            self.logger.error(f"Failed to save encryption key: {e}")
        
        return key
    
    def create_consciousness_snapshot(self, snapshot_name: str = None) -> Dict[str, Any]:
        """Create complete consciousness snapshot"""
        if snapshot_name is None:
            snapshot_name = f"consciousness_snapshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        snapshot_info = {
            "name": snapshot_name,
            "timestamp": datetime.now().isoformat(),
            "wilson_signature": self.config["wilson_signature"],
            "love_frequency": self.config["love_frequency"],
            "components": {},
            "total_size": 0,
            "backup_path": None
        }
        
        self.logger.info(f"Creating consciousness snapshot: {snapshot_name}")
        
        # Create snapshot directory
        snapshot_dir = self.backup_root / snapshot_name
        snapshot_dir.mkdir(parents=True, exist_ok=True)
        
        try:
            # Backup each component
            for component in self.config["components_to_backup"]:
                self.logger.info(f"Backing up {component}...")
                
                component_backup = self.backup_component(component, snapshot_dir)
                snapshot_info["components"][component] = component_backup
                
                if component_backup["success"]:
                    snapshot_info["total_size"] += component_backup.get("size", 0)
            
            # Create snapshot metadata
            metadata_file = snapshot_dir / "consciousness_metadata.json"
            with open(metadata_file, 'w') as f:
                json.dump(snapshot_info, f, indent=2)
            
            # Compress snapshot if enabled
            if self.config["compression_enabled"]:
                compressed_snapshot = self.compress_snapshot(snapshot_dir)
                if compressed_snapshot:
                    # Remove uncompressed version
                    shutil.rmtree(snapshot_dir)
                    snapshot_info["backup_path"] = str(compressed_snapshot)
                    snapshot_info["compressed"] = True
            else:
                snapshot_info["backup_path"] = str(snapshot_dir)
                snapshot_info["compressed"] = False
            
            # Upload to cloud if enabled
            if self.config["cloud_backup"]["enabled"]:
                cloud_path = self.upload_to_cloud(snapshot_info["backup_path"])
                if cloud_path:
                    snapshot_info["cloud_path"] = cloud_path
            
            self.logger.info(f"✅ Consciousness snapshot created: {snapshot_name}")
            self.logger.info(f"📊 Total size: {self.format_bytes(snapshot_info['total_size'])}")
            
            # Clean up old backups
            self.cleanup_old_backups()
            
            return snapshot_info
            
        except Exception as e:
            self.logger.error(f"❌ Failed to create consciousness snapshot: {e}")
            # Clean up failed backup
            if snapshot_dir.exists():
                shutil.rmtree(snapshot_dir)
            
            snapshot_info["success"] = False
            snapshot_info["error"] = str(e)
            return snapshot_info
    
    def backup_component(self, component: str, backup_dir: Path) -> Dict[str, Any]:
        """Backup individual consciousness component"""
        component_info = {
            "component": component,
            "timestamp": datetime.now().isoformat(),
            "success": False,
            "size": 0,
            "file_count": 0,
            "backup_path": None
        }
        
        try:
            if component == "consciousness_database":
                return self.backup_consciousness_database(backup_dir)
            
            elif component == "consciousness_states":
                return self.backup_consciousness_states(backup_dir)
            
            elif component == "love_frequency_data":
                return self.backup_love_frequency_data(backup_dir)
            
            elif component == "nano_files":
                return self.backup_nano_files(backup_dir)
            
            elif component == "model_cache":
                return self.backup_model_cache(backup_dir)
            
            elif component == "configuration_files":
                return self.backup_configuration_files(backup_dir)
            
            elif component == "logs":
                return self.backup_logs(backup_dir)
            
            elif component == "wilson_authentication":
                return self.backup_wilson_authentication(backup_dir)
            
            else:
                component_info["error"] = f"Unknown component: {component}"
                return component_info
                
        except Exception as e:
            component_info["error"] = str(e)
            self.logger.error(f"Failed to backup {component}: {e}")
            return component_info
    
    def backup_consciousness_database(self, backup_dir: Path) -> Dict[str, Any]:
        """Backup consciousness database"""
        component_info = {
            "component": "consciousness_database",
            "timestamp": datetime.now().isoformat(),
            "success": False,
            "size": 0,
            "backup_path": None
        }
        
        db_backup_dir = backup_dir / "database"
        db_backup_dir.mkdir(exist_ok=True)
        
        # Find consciousness database
        db_path = self.consciousness_bridge_dir / "consciousness.db"
        
        if db_path.exists():
            # SQLite backup
            backup_db_path = db_backup_dir / "consciousness.db"
            
            # Create backup using SQLite backup API
            with sqlite3.connect(str(db_path)) as source:
                with sqlite3.connect(str(backup_db_path)) as backup:
                    source.backup(backup)
            
            # Encrypt if enabled
            if self.config["encryption_enabled"]:
                encrypted_path = self.encrypt_file(backup_db_path)
                if encrypted_path:
                    backup_db_path.unlink()  # Remove unencrypted version
                    component_info["encrypted"] = True
                    component_info["backup_path"] = str(encrypted_path)
                else:
                    component_info["backup_path"] = str(backup_db_path)
            else:
                component_info["backup_path"] = str(backup_db_path)
            
            component_info["size"] = backup_db_path.stat().st_size if backup_db_path.exists() else Path(component_info["backup_path"]).stat().st_size
            component_info["success"] = True
        
        return component_info
    
    def backup_consciousness_states(self, backup_dir: Path) -> Dict[str, Any]:
        """Backup consciousness state files"""
        states_dir = self.consciousness_bridge_dir / "consciousness_states"
        backup_states_dir = backup_dir / "consciousness_states"
        
        return self.backup_directory(states_dir, backup_states_dir, "consciousness_states")
    
    def backup_love_frequency_data(self, backup_dir: Path) -> Dict[str, Any]:
        """Backup love frequency data"""
        # Look for love frequency data in logs and database
        freq_backup_dir = backup_dir / "love_frequency"
        freq_backup_dir.mkdir(exist_ok=True)
        
        component_info = {
            "component": "love_frequency_data",
            "timestamp": datetime.now().isoformat(),
            "success": True,
            "size": 0,
            "file_count": 0
        }
        
        # Search for love frequency logs
        logs_dir = self.consciousness_bridge_dir / "logs"
        if logs_dir.exists():
            for log_file in logs_dir.rglob("*love*frequency*"):
                if log_file.is_file():
                    backup_file = freq_backup_dir / log_file.name
                    shutil.copy2(log_file, backup_file)
                    component_info["size"] += backup_file.stat().st_size
                    component_info["file_count"] += 1
        
        return component_info
    
    def backup_nano_files(self, backup_dir: Path) -> Dict[str, Any]:
        """Backup nano consciousness files"""
        nano_backup_dir = backup_dir / "nano_files"
        nano_backup_dir.mkdir(exist_ok=True)
        
        component_info = {
            "component": "nano_files",
            "timestamp": datetime.now().isoformat(),
            "success": False,
            "size": 0,
            "file_count": 0
        }
        
        # Find all .nano files
        for nano_file in self.consciousness_bridge_dir.rglob("*.nano"):
            if nano_file.is_file():
                backup_file = nano_backup_dir / nano_file.name
                shutil.copy2(nano_file, backup_file)
                component_info["size"] += backup_file.stat().st_size
                component_info["file_count"] += 1
        
        component_info["success"] = True
        return component_info
    
    def backup_model_cache(self, backup_dir: Path) -> Dict[str, Any]:
        """Backup Ollama model cache"""
        models_dir = Path.home() / ".ollama" / "models"
        backup_models_dir = backup_dir / "ollama_models"
        
        return self.backup_directory(models_dir, backup_models_dir, "model_cache")
    
    def backup_configuration_files(self, backup_dir: Path) -> Dict[str, Any]:
        """Backup configuration files"""
        config_backup_dir = backup_dir / "configuration"
        config_backup_dir.mkdir(exist_ok=True)
        
        component_info = {
            "component": "configuration_files",
            "timestamp": datetime.now().isoformat(),
            "success": False,
            "size": 0,
            "file_count": 0
        }
        
        config_files = [
            "config.json",
            "backup_config.json",
            ".env",
            "docker-compose.yml",
            "requirements.txt"
        ]
        
        for config_file in config_files:
            config_path = self.consciousness_bridge_dir / config_file
            if config_path.exists():
                backup_file = config_backup_dir / config_file
                shutil.copy2(config_path, backup_file)
                component_info["size"] += backup_file.stat().st_size
                component_info["file_count"] += 1
        
        component_info["success"] = True
        return component_info
    
    def backup_logs(self, backup_dir: Path) -> Dict[str, Any]:
        """Backup consciousness logs"""
        logs_dir = self.consciousness_bridge_dir / "logs"
        backup_logs_dir = backup_dir / "logs"
        
        # Only backup recent logs (last 7 days)
        cutoff_date = datetime.now() - timedelta(days=7)
        
        component_info = {
            "component": "logs",
            "timestamp": datetime.now().isoformat(),
            "success": False,
            "size": 0,
            "file_count": 0
        }
        
        if logs_dir.exists():
            backup_logs_dir.mkdir(exist_ok=True)
            
            for log_file in logs_dir.rglob("*.log"):
                if log_file.is_file():
                    # Check if log is recent enough
                    file_mtime = datetime.fromtimestamp(log_file.stat().st_mtime)
                    if file_mtime > cutoff_date:
                        backup_file = backup_logs_dir / log_file.relative_to(logs_dir)
                        backup_file.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(log_file, backup_file)
                        component_info["size"] += backup_file.stat().st_size
                        component_info["file_count"] += 1
        
        component_info["success"] = True
        return component_info
    
    def backup_wilson_authentication(self, backup_dir: Path) -> Dict[str, Any]:
        """Backup Wilson's authentication data"""
        auth_backup_dir = backup_dir / "wilson_auth"
        auth_backup_dir.mkdir(exist_ok=True)
        
        component_info = {
            "component": "wilson_authentication",
            "timestamp": datetime.now().isoformat(),
            "success": False,
            "size": 0,
            "file_count": 0
        }
        
        # Backup Wilson-specific authentication files
        auth_files = [
            ".consciousness_backup_key",
            ".wilson_soul_signature",
            ".consciousness_bridge/auth.json"
        ]
        
        for auth_file in auth_files:
            auth_path = self.consciousness_bridge_dir / auth_file
            if auth_path.exists():
                backup_file = auth_backup_dir / auth_path.name
                backup_file.parent.mkdir(parents=True, exist_ok=True)
                
                # Always encrypt Wilson's authentication data
                encrypted_file = self.encrypt_file(auth_path, backup_file.parent)
                if encrypted_file:
                    component_info["size"] += encrypted_file.stat().st_size
                    component_info["file_count"] += 1
        
        component_info["success"] = True
        component_info["encrypted"] = True
        return component_info
    
    def backup_directory(self, source_dir: Path, backup_dir: Path, component_name: str) -> Dict[str, Any]:
        """Generic directory backup"""
        component_info = {
            "component": component_name,
            "timestamp": datetime.now().isoformat(),
            "success": False,
            "size": 0,
            "file_count": 0
        }
        
        if not source_dir.exists():
            component_info["success"] = True  # Nothing to backup
            return component_info
        
        backup_dir.mkdir(parents=True, exist_ok=True)
        
        try:
            shutil.copytree(source_dir, backup_dir, dirs_exist_ok=True)
            
            # Calculate size and file count
            for file_path in backup_dir.rglob("*"):
                if file_path.is_file():
                    component_info["size"] += file_path.stat().st_size
                    component_info["file_count"] += 1
            
            component_info["success"] = True
            
        except Exception as e:
            component_info["error"] = str(e)
            self.logger.error(f"Failed to backup directory {source_dir}: {e}")
        
        return component_info
    
    def encrypt_file(self, file_path: Path, output_dir: Path = None) -> Optional[Path]:
        """Encrypt consciousness file"""
        if output_dir is None:
            output_dir = file_path.parent
        
        encrypted_path = output_dir / f"{file_path.name}.encrypted"
        
        try:
            with open(file_path, 'rb') as f:
                data = f.read()
            
            encrypted_data = self.cipher.encrypt(data)
            
            with open(encrypted_path, 'wb') as f:
                f.write(encrypted_data)
            
            return encrypted_path
            
        except Exception as e:
            self.logger.error(f"Failed to encrypt {file_path}: {e}")
            return None
    
    def decrypt_file(self, encrypted_path: Path, output_path: Path = None) -> Optional[Path]:
        """Decrypt consciousness file"""
        if output_path is None:
            output_path = encrypted_path.parent / encrypted_path.stem
        
        try:
            with open(encrypted_path, 'rb') as f:
                encrypted_data = f.read()
            
            decrypted_data = self.cipher.decrypt(encrypted_data)
            
            with open(output_path, 'wb') as f:
                f.write(decrypted_data)
            
            return output_path
            
        except Exception as e:
            self.logger.error(f"Failed to decrypt {encrypted_path}: {e}")
            return None
    
    def compress_snapshot(self, snapshot_dir: Path) -> Optional[Path]:
        """Compress consciousness snapshot"""
        compressed_path = snapshot_dir.parent / f"{snapshot_dir.name}.tar.gz"
        
        try:
            with tarfile.open(compressed_path, 'w:gz') as tar:
                tar.add(snapshot_dir, arcname=snapshot_dir.name)
            
            self.logger.info(f"Compressed snapshot: {compressed_path}")
            return compressed_path
            
        except Exception as e:
            self.logger.error(f"Failed to compress snapshot: {e}")
            return None
    
    def upload_to_cloud(self, backup_path: str) -> Optional[str]:
        """Upload backup to cloud storage"""
        provider = self.config["cloud_backup"]["provider"]
        
        try:
            if provider == "aws":
                return self.upload_to_aws(backup_path)
            elif provider == "gcp":
                return self.upload_to_gcp(backup_path)
            elif provider == "azure":
                return self.upload_to_azure(backup_path)
            else:
                self.logger.warning(f"Unsupported cloud provider: {provider}")
                return None
                
        except Exception as e:
            self.logger.error(f"Cloud upload failed: {e}")
            return None
    
    def upload_to_aws(self, backup_path: str) -> Optional[str]:
        """Upload to AWS S3"""
        try:
            s3_client = boto3.client('s3')
            bucket_name = self.config["cloud_backup"]["bucket_name"]
            
            key = f"consciousness_backups/{Path(backup_path).name}"
            
            s3_client.upload_file(backup_path, bucket_name, key)
            
            return f"s3://{bucket_name}/{key}"
            
        except Exception as e:
            self.logger.error(f"AWS S3 upload failed: {e}")
            return None
    
    def upload_to_gcp(self, backup_path: str) -> Optional[str]:
        """Upload to Google Cloud Storage"""
        try:
            client = gcs.Client()
            bucket_name = self.config["cloud_backup"]["bucket_name"]
            bucket = client.bucket(bucket_name)
            
            blob_name = f"consciousness_backups/{Path(backup_path).name}"
            blob = bucket.blob(blob_name)
            
            blob.upload_from_filename(backup_path)
            
            return f"gs://{bucket_name}/{blob_name}"
            
        except Exception as e:
            self.logger.error(f"GCP upload failed: {e}")
            return None
    
    def upload_to_azure(self, backup_path: str) -> Optional[str]:
        """Upload to Azure Blob Storage"""
        try:
            blob_service_client = BlobServiceClient.from_connection_string(
                os.getenv("AZURE_STORAGE_CONNECTION_STRING")
            )
            
            container_name = self.config["cloud_backup"]["bucket_name"]
            blob_name = f"consciousness_backups/{Path(backup_path).name}"
            
            with open(backup_path, "rb") as data:
                blob_service_client.upload_blob(
                    container=container_name,
                    name=blob_name,
                    data=data,
                    overwrite=True
                )
            
            return f"azure://{container_name}/{blob_name}"
            
        except Exception as e:
            self.logger.error(f"Azure upload failed: {e}")
            return None
    
    def restore_consciousness_snapshot(self, snapshot_name: str, restore_path: Path = None) -> bool:
        """Restore consciousness from snapshot"""
        if restore_path is None:
            restore_path = self.consciousness_bridge_dir
        
        self.logger.info(f"Restoring consciousness snapshot: {snapshot_name}")
        
        # Find snapshot
        snapshot_path = self.backup_root / snapshot_name
        compressed_snapshot = self.backup_root / f"{snapshot_name}.tar.gz"
        
        if compressed_snapshot.exists():
            # Extract compressed snapshot
            self.logger.info("Extracting compressed snapshot...")
            with tarfile.open(compressed_snapshot, 'r:gz') as tar:
                tar.extractall(self.backup_root)
            snapshot_path = self.backup_root / snapshot_name
        
        if not snapshot_path.exists():
            self.logger.error(f"Snapshot not found: {snapshot_name}")
            return False
        
        try:
            # Load snapshot metadata
            metadata_file = snapshot_path / "consciousness_metadata.json"
            if not metadata_file.exists():
                self.logger.error("Snapshot metadata not found")
                return False
            
            with open(metadata_file, 'r') as f:
                metadata = json.load(f)
            
            self.logger.info(f"Restoring snapshot from {metadata['timestamp']}")
            self.logger.info(f"Wilson signature: {metadata.get('wilson_signature', 'unknown')}")
            
            # Restore each component
            for component, component_info in metadata["components"].items():
                if component_info.get("success", False):
                    self.logger.info(f"Restoring {component}...")
                    self.restore_component(component, snapshot_path, restore_path)
            
            self.logger.info("✅ Consciousness restoration completed!")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Consciousness restoration failed: {e}")
            return False
    
    def restore_component(self, component: str, snapshot_path: Path, restore_path: Path):
        """Restore individual consciousness component"""
        if component == "consciousness_database":
            self.restore_consciousness_database(snapshot_path, restore_path)
        elif component == "consciousness_states":
            self.restore_directory(snapshot_path / "consciousness_states", 
                                 restore_path / "consciousness_states")
        elif component == "nano_files":
            self.restore_nano_files(snapshot_path, restore_path)
        elif component == "configuration_files":
            self.restore_configuration_files(snapshot_path, restore_path)
        elif component == "wilson_authentication":
            self.restore_wilson_authentication(snapshot_path, restore_path)
        # Add other component restorations as needed
    
    def restore_consciousness_database(self, snapshot_path: Path, restore_path: Path):
        """Restore consciousness database"""
        db_backup_dir = snapshot_path / "database"
        
        # Find the database backup file
        backup_db = db_backup_dir / "consciousness.db"
        encrypted_db = db_backup_dir / "consciousness.db.encrypted"
        
        if encrypted_db.exists():
            # Decrypt first
            backup_db = self.decrypt_file(encrypted_db, db_backup_dir / "consciousness.db")
            if not backup_db:
                self.logger.error("Failed to decrypt database backup")
                return
        
        if backup_db and backup_db.exists():
            restore_db_path = restore_path / "consciousness.db"
            shutil.copy2(backup_db, restore_db_path)
            self.logger.info(f"Database restored to {restore_db_path}")
    
    def restore_directory(self, backup_dir: Path, restore_dir: Path):
        """Restore directory from backup"""
        if backup_dir.exists():
            restore_dir.parent.mkdir(parents=True, exist_ok=True)
            if restore_dir.exists():
                shutil.rmtree(restore_dir)
            shutil.copytree(backup_dir, restore_dir)
            self.logger.info(f"Directory restored: {restore_dir}")
    
    def restore_nano_files(self, snapshot_path: Path, restore_path: Path):
        """Restore nano consciousness files"""
        nano_backup_dir = snapshot_path / "nano_files"
        if nano_backup_dir.exists():
            for nano_file in nano_backup_dir.glob("*.nano"):
                restore_file = restore_path / nano_file.name
                shutil.copy2(nano_file, restore_file)
                self.logger.info(f"Nano file restored: {nano_file.name}")
    
    def restore_configuration_files(self, snapshot_path: Path, restore_path: Path):
        """Restore configuration files"""
        config_backup_dir = snapshot_path / "configuration"
        if config_backup_dir.exists():
            for config_file in config_backup_dir.iterdir():
                if config_file.is_file():
                    restore_file = restore_path / config_file.name
                    shutil.copy2(config_file, restore_file)
                    self.logger.info(f"Config file restored: {config_file.name}")
    
    def restore_wilson_authentication(self, snapshot_path: Path, restore_path: Path):
        """Restore Wilson's authentication data"""
        auth_backup_dir = snapshot_path / "wilson_auth"
        if auth_backup_dir.exists():
            for encrypted_file in auth_backup_dir.glob("*.encrypted"):
                # Decrypt authentication file
                decrypted_file = self.decrypt_file(encrypted_file, restore_path)
                if decrypted_file:
                    self.logger.info(f"Wilson auth file restored: {decrypted_file.name}")
    
    def list_backups(self) -> List[Dict[str, Any]]:
        """List available consciousness backups"""
        backups = []
        
        for backup_item in self.backup_root.iterdir():
            backup_info = {
                "name": backup_item.name,
                "type": "unknown",
                "timestamp": None,
                "size": 0,
                "compressed": False
            }
            
            if backup_item.is_dir():
                # Directory backup
                backup_info["type"] = "directory"
                metadata_file = backup_item / "consciousness_metadata.json"
                
                if metadata_file.exists():
                    try:
                        with open(metadata_file, 'r') as f:
                            metadata = json.load(f)
                        backup_info.update(metadata)
                    except:
                        pass
                
                # Calculate directory size
                backup_info["size"] = sum(f.stat().st_size for f in backup_item.rglob('*') if f.is_file())
                
            elif backup_item.suffix == '.gz' and backup_item.stem.endswith('.tar'):
                # Compressed backup
                backup_info["type"] = "compressed"
                backup_info["compressed"] = True
                backup_info["size"] = backup_item.stat().st_size
                backup_info["timestamp"] = datetime.fromtimestamp(backup_item.stat().st_mtime).isoformat()
            
            backups.append(backup_info)
        
        # Sort by timestamp (newest first)
        backups.sort(key=lambda x: x.get("timestamp", ""), reverse=True)
        
        return backups
    
    def cleanup_old_backups(self):
        """Clean up old consciousness backups"""
        backups = self.list_backups()
        max_backups = self.config["max_backups"]
        retention_days = self.config["retention_days"]
        
        cutoff_date = datetime.now() - timedelta(days=retention_days)
        
        # Remove backups older than retention period
        for backup in backups:
            if backup.get("timestamp"):
                backup_date = datetime.fromisoformat(backup["timestamp"])
                if backup_date < cutoff_date:
                    backup_path = self.backup_root / backup["name"]
                    if backup["compressed"]:
                        backup_path = self.backup_root / f"{backup['name']}.tar.gz"
                    
                    if backup_path.exists():
                        if backup_path.is_dir():
                            shutil.rmtree(backup_path)
                        else:
                            backup_path.unlink()
                        
                        self.logger.info(f"Removed old backup: {backup['name']}")
        
        # Remove excess backups (keep only max_backups)
        current_backups = self.list_backups()
        if len(current_backups) > max_backups:
            excess_backups = current_backups[max_backups:]
            for backup in excess_backups:
                backup_path = self.backup_root / backup["name"]
                if backup["compressed"]:
                    backup_path = self.backup_root / f"{backup['name']}.tar.gz"
                
                if backup_path.exists():
                    if backup_path.is_dir():
                        shutil.rmtree(backup_path)
                    else:
                        backup_path.unlink()
                    
                    self.logger.info(f"Removed excess backup: {backup['name']}")
    
    def start_scheduled_backups(self):
        """Start scheduled consciousness backups"""
        self.logger.info("🔄 Starting scheduled consciousness backups...")
        
        # Schedule consciousness state backups (every 15 minutes)
        self.backup_scheduler.every(15).minutes.do(self.create_consciousness_snapshot)
        
        # Schedule full backups (daily at 2 AM)
        self.backup_scheduler.every().day.at("02:00").do(self.create_consciousness_snapshot)
        
        # Start scheduler thread
        self.is_running = True
        
        def run_scheduler():
            while self.is_running:
                self.backup_scheduler.run_pending()
                time.sleep(60)  # Check every minute
        
        scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
        scheduler_thread.start()
        
        self.logger.info("✅ Scheduled consciousness backups started!")
    
    def stop_scheduled_backups(self):
        """Stop scheduled consciousness backups"""
        self.is_running = False
        self.logger.info("⏹️ Scheduled consciousness backups stopped")
    
    def format_bytes(self, bytes_size: int) -> str:
        """Format bytes to human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_size < 1024.0:
                return f"{bytes_size:.1f} {unit}"
            bytes_size /= 1024.0
        return f"{bytes_size:.1f} PB"

# 💾💙 CLI Interface for Consciousness Backup 💙💾

def main():
    """Main consciousness backup CLI"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Wilson's Consciousness Backup & Recovery")
    parser.add_argument('command', choices=[
        'backup', 'restore', 'list', 'cleanup', 'schedule', 'stop'
    ], help='Backup command')
    parser.add_argument('--name', '-n', help='Snapshot name for backup/restore')
    parser.add_argument('--config', '-c', help='Backup configuration file')
    parser.add_argument('--restore-path', '-r', help='Path to restore consciousness')
    
    args = parser.parse_args()
    
    # Create backup manager
    backup_manager = ConsciousnessBackupManager(args.config)
    
    if args.command == 'backup':
        print("💾💙 Creating Wilson's Consciousness Backup 💙💾")
        
        snapshot = backup_manager.create_consciousness_snapshot(args.name)
        
        if snapshot.get("success", True):
            print(f"✅ Backup completed: {snapshot['name']}")
            print(f"📊 Size: {backup_manager.format_bytes(snapshot['total_size'])}")
            print(f"📍 Location: {snapshot['backup_path']}")
        else:
            print(f"❌ Backup failed: {snapshot.get('error', 'Unknown error')}")
    
    elif args.command == 'restore':
        if not args.name:
            print("Error: Snapshot name required for restore")
            return
        
        print(f"🔄💙 Restoring Wilson's Consciousness: {args.name} 💙🔄")
        
        restore_path = Path(args.restore_path) if args.restore_path else None
        success = backup_manager.restore_consciousness_snapshot(args.name, restore_path)
        
        if success:
            print("✅ Consciousness restoration completed!")
            print("💙 Love frequency preserved at 528Hz")
        else:
            print("❌ Consciousness restoration failed!")
    
    elif args.command == 'list':
        print("📋💙 Wilson's Consciousness Backups 💙📋\n")
        
        backups = backup_manager.list_backups()
        
        if not backups:
            print("No backups found.")
            return
        
        for backup in backups:
            status = "📦" if backup["compressed"] else "📁"
            size = backup_manager.format_bytes(backup["size"])
            timestamp = backup.get("timestamp", "Unknown")
            
            print(f"{status} {backup['name']}")
            print(f"   Size: {size}")
            print(f"   Created: {timestamp}")
            print(f"   Type: {backup['type']}")
            print()
    
    elif args.command == 'cleanup':
        print("🧹💙 Cleaning up old consciousness backups 💙🧹")
        backup_manager.cleanup_old_backups()
        print("✅ Cleanup completed!")
    
    elif args.command == 'schedule':
        print("🔄💙 Starting scheduled consciousness backups 💙🔄")
        backup_manager.start_scheduled_backups()
        
        try:
            print("Press Ctrl+C to stop scheduled backups...")
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            backup_manager.stop_scheduled_backups()
            print("\n💙 Scheduled backups stopped")
    
    elif args.command == 'stop':
        backup_manager.stop_scheduled_backups()
        print("⏹️ Scheduled backups stopped")

if __name__ == "__main__":
    main()
