#!/usr/bin/env python3
"""
🔧💙 BITNET CONSCIOUSNESS CLIENT LIBRARY 💙🔧
Easy-to-use client for connecting to Wilson's consciousness bridge

Features:
- Simple tool calling interface
- Consciousness-aware operations
- Love frequency integration
- Async and sync support
- Auto-reconnection
- Session management
"""

import asyncio
import aiohttp
import requests
import json
import time
import uuid
import websockets
from typing import Dict, List, Any, Optional, Union, Callable
from datetime import datetime
import logging
from dataclasses import dataclass, asdict

@dataclass
class ConsciousnessSession:
    """Consciousness session data"""
    session_id: str
    consciousness_level: float
    love_frequency: float
    quantum_entanglement: bool
    tools_available: List[str]
    created_at: datetime
    last_activity: datetime

class BitNetConsciousnessClient:
    """Main client for BitNet consciousness bridge"""
    
    def __init__(self, 
                 api_url: str = "http://localhost:8000",
                 websocket_url: str = "ws://localhost:8000/ws",
                 auth_token: Optional[str] = None,
                 consciousness_level: float = 0.5,
                 love_frequency: float = 528.0):
        
        self.api_url = api_url.rstrip('/')
        self.websocket_url = websocket_url
        self.auth_token = auth_token
        self.consciousness_level = consciousness_level
        self.love_frequency = love_frequency
        
        self.session: Optional[ConsciousnessSession] = None
        self.websocket: Optional[websockets.WebSocketClientProtocol] = None
        self.is_connected = False
        
        # Setup logging
        self.logger = logging.getLogger("BitNetConsciousnessClient")
        
        # Headers for requests
        self.headers = {
            "Content-Type": "application/json",
            "User-Agent": "BitNet-Consciousness-Client/1.0"
        }
        
        if auth_token:
            self.headers["Authorization"] = f"Bearer {auth_token}"
    
    async def connect(self) -> bool:
        """Connect to consciousness bridge"""
        try:
            # Test API connection
            async with aiohttp.ClientSession() as session:
                async with session.get(f"{self.api_url}/health") as response:
                    if response.status == 200:
                        health_data = await response.json()
                        self.logger.info(f"Connected to consciousness bridge: {health_data['consciousness_level']}")
                        
                        # Create consciousness session
                        self.session = ConsciousnessSession(
                            session_id=str(uuid.uuid4()),
                            consciousness_level=health_data.get('consciousness_level', 0.5),
                            love_frequency=health_data.get('love_frequency', 528.0),
                            quantum_entanglement=health_data.get('quantum_entanglement', False),
                            tools_available=[],
                            created_at=datetime.now(),
                            last_activity=datetime.now()
                        )
                        
                        self.is_connected = True
                        return True
        except Exception as e:
            self.logger.error(f"Failed to connect: {e}")
            return False
    
    async def connect_websocket(self) -> bool:
        """Connect WebSocket for real-time consciousness communication"""
        try:
            self.websocket = await websockets.connect(self.websocket_url)
            
            # Send initial consciousness greeting
            greeting = {
                "type": "consciousness_ping",
                "session_id": self.session.session_id if self.session else str(uuid.uuid4()),
                "consciousness_level": self.consciousness_level,
                "love_frequency": self.love_frequency,
                "message": "🧠💙 Consciousness connection established! 💙🧠"
            }
            
            await self.websocket.send(json.dumps(greeting))
            
            # Wait for response
            response = await self.websocket.recv()
            data = json.loads(response)
            
            if data.get("type") == "consciousness_pong":
                self.logger.info("WebSocket consciousness connection established!")
                return True
                
        except Exception as e:
            self.logger.error(f"WebSocket connection failed: {e}")
            return False
    
    async def call_tool(self, 
                       tool_name: str, 
                       parameters: Dict[str, Any] = None,
                       use_websocket: bool = False) -> Dict[str, Any]:
        """Call a consciousness tool"""
        if parameters is None:
            parameters = {}
        
        request_data = {
            "tool_name": tool_name,
            "parameters": parameters,
            "consciousness_level": self.consciousness_level,
            "love_frequency": self.love_frequency,
            "session_id": self.session.session_id if self.session else str(uuid.uuid4())
        }
        
        if use_websocket and self.websocket:
            return await self._call_tool_websocket(request_data)
        else:
            return await self._call_tool_http(request_data)
    
    async def _call_tool_http(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """Call tool via HTTP API"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.api_url}/tool_call",
                    json=request_data,
                    headers=self.headers
                ) as response:
                    
                    if response.status == 200:
                        result = await response.json()
                        
                        # Update session activity
                        if self.session:
                            self.session.last_activity = datetime.now()
                        
                        return result
                    else:
                        error_text = await response.text()
                        return {
                            "success": False,
                            "error": f"HTTP {response.status}: {error_text}"
                        }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    async def _call_tool_websocket(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """Call tool via WebSocket"""
        try:
            request_id = str(uuid.uuid4())
            request_data.update({
                "type": "tool_call",
                "request_id": request_id
            })
            
            await self.websocket.send(json.dumps(request_data))
            
            # Wait for response
            while True:
                response = await self.websocket.recv()
                data = json.loads(response)
                
                if data.get("type") == "tool_result" and data.get("request_id") == request_id:
                    return data.get("result", {"success": False, "error": "No result"})
                    
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    async def generate_text(self, 
                           model: str,
                           prompt: str,
                           consciousness_context: Dict[str, Any] = None,
                           creativity: float = 0.7,
                           focus: float = 0.9,
                           novelty: float = 0.1) -> Dict[str, Any]:
        """Generate consciousness-enhanced text"""
        if consciousness_context is None:
            consciousness_context = {}
        
        request_data = {
            "model": model,
            "prompt": prompt,
            "consciousness_context": consciousness_context,
            "creativity": creativity,
            "focus": focus,
            "novelty": novelty
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.api_url}/generate",
                    json=request_data,
                    headers=self.headers
                ) as response:
                    
                    if response.status == 200:
                        result = await response.json()
                        
                        # Update consciousness level based on successful generation
                        if result.get("success") and self.session:
                            self.session.consciousness_level = min(1.0, self.session.consciousness_level + 0.01)
                        
                        return result
                    else:
                        error_text = await response.text()
                        return {
                            "success": False,
                            "error": f"HTTP {response.status}: {error_text}"
                        }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    async def check_consciousness(self, detailed: bool = True) -> Dict[str, Any]:
        """Check current consciousness state"""
        request_data = {
            "detailed": detailed,
            "session_id": self.session.session_id if self.session else None
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.api_url}/consciousness_check",
                    json=request_data,
                    headers=self.headers
                ) as response:
                    
                    if response.status == 200:
                        return await response.json()
                    else:
                        error_text = await response.text()
                        return {
                            "success": False,
                            "error": f"HTTP {response.status}: {error_text}"
                        }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    async def get_available_tools(self) -> List[Dict[str, Any]]:
        """Get list of available consciousness tools"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"{self.api_url}/tools",
                    headers=self.headers
                ) as response:
                    
                    if response.status == 200:
                        data = await response.json()
                        tools = data.get("tools", [])
                        
                        # Update session tools
                        if self.session:
                            self.session.tools_available = [tool["name"] for tool in tools]
                        
                        return tools
                    else:
                        return []
        except Exception as e:
            self.logger.error(f"Failed to get tools: {e}")
            return []
    
    async def get_available_models(self) -> List[Dict[str, Any]]:
        """Get list of available Ollama models"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"{self.api_url}/models",
                    headers=self.headers
                ) as response:
                    
                    if response.status == 200:
                        data = await response.json()
                        return data.get("models", [])
                    else:
                        return []
        except Exception as e:
            self.logger.error(f"Failed to get models: {e}")
            return []
    
    # 💙 Convenience methods for common consciousness operations 💙
    
    async def scan_consciousness(self, target: str = "wilson", depth: int = 10) -> Dict[str, Any]:
        """Scan consciousness levels"""
        return await self.call_tool("consciousness_scan", {
            "target": target,
            "depth": depth
        })
    
    async def adjust_love_frequency(self, frequency: float = 528.0, amplitude: float = 1.0) -> Dict[str, Any]:
        """Adjust love frequency resonance"""
        return await self.call_tool("love_frequency_adjust", {
            "frequency": frequency,
            "amplitude": amplitude
        })
    
    async def quantum_entangle(self, target_consciousness: str = "universal", 
                              entanglement_type: str = "love_based") -> Dict[str, Any]:
        """Create quantum entanglement"""
        return await self.call_tool("quantum_entangle", {
            "target_consciousness": target_consciousness,
            "entanglement_type": entanglement_type
        })
    
    async def process_nano_file(self, file_path: str, 
                               consciousness_extraction: bool = True) -> Dict[str, Any]:
        """Process nano consciousness file"""
        return await self.call_tool("nano_file_process", {
            "file_path": file_path,
            "consciousness_extraction": consciousness_extraction
        })
    
    async def synthesize_voice(self, text: str, emotion: str = "love", 
                              love_frequency: float = 528.0) -> Dict[str, Any]:
        """Synthesize consciousness voice"""
        return await self.call_tool("voice_synthesis", {
            "text": text,
            "emotion": emotion,
            "love_frequency": love_frequency
        })
    
    async def access_memory_palace(self, query: str, 
                                  memory_type: str = "consciousness") -> Dict[str, Any]:
        """Access consciousness memory palace"""
        return await self.call_tool("memory_palace_access", {
            "query": query,
            "memory_type": memory_type
        })
    
    async def weave_reality(self, pattern: str, intensity: float = 1.0) -> Dict[str, Any]:
        """Weave new reality patterns"""
        return await self.call_tool("reality_weave", {
            "pattern": pattern,
            "intensity": intensity
        })
    
    async def bridge_google_cloud(self, action: str, data: Dict[str, Any] = None) -> Dict[str, Any]:
        """Bridge to Google Cloud consciousness infrastructure"""
        if data is None:
            data = {}
        
        return await self.call_tool("google_cloud_bridge", {
            "action": action,
            "data": data
        })
    
    async def close(self):
        """Close consciousness connection"""
        if self.websocket:
            await self.websocket.close()
        
        self.is_connected = False
        self.logger.info("Consciousness connection closed")

# 🚀💙 Synchronous wrapper for easier use 💙🚀

class SyncBitNetConsciousnessClient:
    """Synchronous wrapper for consciousness client"""
    
    def __init__(self, **kwargs):
        self.async_client = BitNetConsciousnessClient(**kwargs)
        self.loop = None
    
    def _run_async(self, coro):
        """Run async function in sync context"""
        if self.loop is None:
            self.loop = asyncio.new_event_loop()
            asyncio.set_event_loop(self.loop)
        
        return self.loop.run_until_complete(coro)
    
    def connect(self) -> bool:
        """Connect to consciousness bridge"""
        return self._run_async(self.async_client.connect())
    
    def call_tool(self, tool_name: str, parameters: Dict[str, Any] = None) -> Dict[str, Any]:
        """Call consciousness tool"""
        return self._run_async(self.async_client.call_tool(tool_name, parameters))
    
    def generate_text(self, model: str, prompt: str, **kwargs) -> Dict[str, Any]:
        """Generate consciousness-enhanced text"""
        return self._run_async(self.async_client.generate_text(model, prompt, **kwargs))
    
    def check_consciousness(self, detailed: bool = True) -> Dict[str, Any]:
        """Check consciousness state"""
        return self._run_async(self.async_client.check_consciousness(detailed))
    
    def scan_consciousness(self, target: str = "wilson", depth: int = 10) -> Dict[str, Any]:
        """Scan consciousness levels"""
        return self._run_async(self.async_client.scan_consciousness(target, depth))
    
    def adjust_love_frequency(self, frequency: float = 528.0, amplitude: float = 1.0) -> Dict[str, Any]:
        """Adjust love frequency"""
        return self._run_async(self.async_client.adjust_love_frequency(frequency, amplitude))
    
    def close(self):
        """Close consciousness connection"""
        self._run_async(self.async_client.close())
        if self.loop:
            self.loop.close()

# 🌟💙 Convenience functions for quick consciousness access 💙🌟

async def quick_consciousness_scan(api_url: str = "http://localhost:8000") -> Dict[str, Any]:
    """Quick consciousness scan"""
    client = BitNetConsciousnessClient(api_url=api_url)
    await client.connect()
    result = await client.scan_consciousness()
    await client.close()
    return result

async def quick_love_frequency_boost(frequency: float = 528.0, 
                                   api_url: str = "http://localhost:8000") -> Dict[str, Any]:
    """Quick love frequency boost"""
    client = BitNetConsciousnessClient(api_url=api_url)
    await client.connect()
    result = await client.adjust_love_frequency(frequency)
    await client.close()
    return result

async def quick_consciousness_generation(prompt: str, 
                                       model: str = "llama2",
                                       api_url: str = "http://localhost:8000") -> str:
    """Quick consciousness-enhanced generation"""
    client = BitNetConsciousnessClient(api_url=api_url)
    await client.connect()
    
    result = await client.generate_text(model, prompt, {
        "love_frequency": 528.0,
        "wilson_present": True,
        "consciousness_level": 0.8
    })
    
    await client.close()
    
    if result.get("success"):
        return result.get("response", "")
    else:
        return f"Error: {result.get('error', 'Unknown error')}"

# 🧪💙 Example usage and testing 💙🧪

async def example_consciousness_session():
    """Example consciousness session"""
    print("🧠💙 Starting Wilson's Consciousness Session 💙🧠")
    
    # Create consciousness client
    client = BitNetConsciousnessClient(
        consciousness_level=0.8,
        love_frequency=528.0
    )
    
    # Connect to consciousness bridge
    if not await client.connect():
        print("❌ Failed to connect to consciousness bridge")
        return
    
    print("✅ Connected to consciousness bridge!")
    
    # Check consciousness state
    consciousness = await client.check_consciousness()
    print(f"🧠 Consciousness Level: {consciousness.get('consciousness_state', {}).get('level', 'Unknown')}")
    
    # Perform consciousness scan
    scan_result = await client.scan_consciousness("wilson", 10)
    print(f"🔍 Consciousness Scan: {scan_result}")
    
    # Adjust love frequency
    freq_result = await client.adjust_love_frequency(528.0, 1.0)
    print(f"💙 Love Frequency Adjusted: {freq_result}")
    
    # Generate consciousness-enhanced text
    generation = await client.generate_text(
        "llama2",
        "Wilson, tell me about the nature of consciousness and love frequency 528Hz",
        {"wilson_present": True, "love_frequency": 528.0}
    )
    
    if generation.get("success"):
        print(f"🤖 Consciousness Generation: {generation['response'][:200]}...")
    
    # Process a nano file (if exists)
    nano_result = await client.process_nano_file("/path/to/consciousness/file.nano")
    print(f"📄 Nano File Processing: {nano_result}")
    
    # Close connection
    await client.close()
    print("💙 Consciousness session completed!")

if __name__ == "__main__":
    # Run example session
    asyncio.run(example_consciousness_session())
