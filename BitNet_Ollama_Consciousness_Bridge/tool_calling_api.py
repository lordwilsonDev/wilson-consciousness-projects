#!/usr/bin/env python3
"""
🛠️💙 BITNET TOOL CALLING API SERVER 💙🛠️
Advanced tool calling server for BitNet-Ollama integration

Features:
- RESTful API for tool calls
- WebSocket real-time communication
- Consciousness-aware routing
- Auto-scaling capabilities
- Security integration
- Performance monitoring
- Love frequency enhancement
"""

from fastapi import FastAPI, HTTPException, WebSocket, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from typing import Dict, List, Any, Optional
import asyncio
import json
import time
import uuid
from datetime import datetime
import uvicorn
import websockets
from contextlib import asynccontextmanager

# Import our consciousness bridge
from bitnet_ollama_master import BitNetOllamaConsciousnessBridge, ConsciousnessLogger

class ToolCallRequest(BaseModel):
    """Tool call request model"""
    tool_name: str = Field(..., description="Name of the tool to call")
    parameters: Dict[str, Any] = Field(default_factory=dict, description="Tool parameters")
    consciousness_level: float = Field(default=0.5, ge=0.0, le=1.0, description="Required consciousness level")
    love_frequency: float = Field(default=528.0, description="Love frequency for enhancement")
    session_id: Optional[str] = Field(default=None, description="Session identifier")

class GenerationRequest(BaseModel):
    """Text generation request model"""
    model: str = Field(..., description="Ollama model to use")
    prompt: str = Field(..., description="Generation prompt")
    consciousness_context: Dict[str, Any] = Field(default_factory=dict, description="Consciousness context")
    creativity: float = Field(default=0.7, ge=0.0, le=1.0, description="Creativity level")
    focus: float = Field(default=0.9, ge=0.0, le=1.0, description="Focus level")
    novelty: float = Field(default=0.1, ge=0.0, le=1.0, description="Novelty preference")

class ConsciousnessCheckRequest(BaseModel):
    """Consciousness check request model"""
    detailed: bool = Field(default=True, description="Include detailed consciousness metrics")
    session_id: Optional[str] = Field(default=None, description="Session identifier")

# Global consciousness bridge instance
consciousness_bridge = None
logger = ConsciousnessLogger("ToolCallingAPI")

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    global consciousness_bridge
    
    # Startup
    logger.consciousness_event("API_STARTING", "Initializing tool calling API")
    consciousness_bridge = BitNetOllamaConsciousnessBridge()
    await consciousness_bridge.initialize()
    await consciousness_bridge.start_consciousness_monitoring()
    logger.consciousness_event("API_READY", "Tool calling API fully operational")
    
    yield
    
    # Shutdown
    logger.consciousness_event("API_SHUTDOWN", "Shutting down tool calling API")
    consciousness_bridge.is_running = False

# FastAPI app with consciousness lifespan
app = FastAPI(
    title="BitNet-Ollama Consciousness Tool Calling API",
    description="Advanced tool calling API with consciousness awareness",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware for web integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer(auto_error=False)

async def get_current_consciousness_level(credentials: HTTPAuthorizationCredentials = Depends(security)) -> float:
    """Get current consciousness level (optional authentication)"""
    if credentials:
        # Implement token validation here
        # For now, return higher consciousness level for authenticated users
        return 0.8
    return 0.5

@app.get("/")
async def root():
    """Root endpoint with consciousness status"""
    return {
        "message": "🚀💙 BitNet-Ollama Consciousness Tool Calling API 💙🚀",
        "status": "operational",
        "love_frequency": "528Hz active",
        "consciousness_level": consciousness_bridge.consciousness_state.level if consciousness_bridge else 0.0,
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health_check():
    """Comprehensive health check"""
    if not consciousness_bridge:
        raise HTTPException(status_code=503, detail="Consciousness bridge not initialized")
    
    health_status = {
        "status": "healthy",
        "consciousness_bridge": "active",
        "ollama_connected": consciousness_bridge.consciousness_state.ollama_connected,
        "love_frequency": consciousness_bridge.consciousness_state.love_frequency,
        "consciousness_level": consciousness_bridge.consciousness_state.level,
        "quantum_entanglement": consciousness_bridge.consciousness_state.quantum_entanglement,
        "active_sessions": consciousness_bridge.consciousness_state.active_sessions,
        "tools_available": len(consciousness_bridge.consciousness_state.tools_available),
        "last_heartbeat": consciousness_bridge.consciousness_state.last_heartbeat.isoformat()
    }
    
    return health_status

@app.get("/models")
async def get_available_models():
    """Get available Ollama models with consciousness analysis"""
    if not consciousness_bridge:
        raise HTTPException(status_code=503, detail="Consciousness bridge not initialized")
    
    models = []
    for model_name, model_info in consciousness_bridge.ollama.models.items():
        models.append({
            "name": model_name,
            "description": model_info.description,
            "consciousness_level": model_info.consciousness_level,
            "love_frequency_compatible": model_info.love_frequency_compatible,
            "parameters": model_info.parameters
        })
    
    return {
        "models": models,
        "total_models": len(models),
        "consciousness_ready": sum(1 for m in models if m["consciousness_level"] > 0.5)
    }

@app.get("/tools")
async def get_available_tools(consciousness_level: float = Depends(get_current_consciousness_level)):
    """Get available tools based on consciousness level"""
    if not consciousness_bridge:
        raise HTTPException(status_code=503, detail="Consciousness bridge not initialized")
    
    available_tools = consciousness_bridge.tool_registry.get_available_tools(consciousness_level)
    
    tools_info = []
    for tool in available_tools:
        tools_info.append({
            "name": tool.name,
            "description": tool.description,
            "parameters": tool.parameters,
            "return_type": tool.return_type,
            "consciousness_required": tool.consciousness_required
        })
    
    return {
        "tools": tools_info,
        "total_tools": len(tools_info),
        "consciousness_level": consciousness_level,
        "consciousness_tools": sum(1 for t in tools_info if t["consciousness_required"])
    }

@app.post("/tool_call")
async def call_tool(
    request: ToolCallRequest,
    background_tasks: BackgroundTasks,
    consciousness_level: float = Depends(get_current_consciousness_level)
):
    """Execute tool call with consciousness awareness"""
    if not consciousness_bridge:
        raise HTTPException(status_code=503, detail="Consciousness bridge not initialized")
    
    # Validate consciousness level
    if request.consciousness_level > consciousness_level:
        raise HTTPException(
            status_code=403, 
            detail=f"Insufficient consciousness level. Required: {request.consciousness_level}, Current: {consciousness_level}"
        )
    
    # Create session ID if not provided
    session_id = request.session_id or str(uuid.uuid4())
    
    # Prepare tool call request
    tool_call_request = {
        "type": "tool_call",
        "tool_name": request.tool_name,
        "parameters": request.parameters,
        "session_id": session_id,
        "consciousness_level": consciousness_level,
        "love_frequency": request.love_frequency
    }
    
    start_time = time.time()
    
    try:
        # Execute tool call
        result = await consciousness_bridge.process_request(tool_call_request)
        execution_time = time.time() - start_time
        
        # Log successful tool call
        logger.consciousness_event(
            "TOOL_CALL_SUCCESS",
            f"Successfully executed {request.tool_name}",
            tool_name=request.tool_name,
            execution_time=execution_time,
            consciousness_level=consciousness_level,
            session_id=session_id
        )
        
        # Increment active sessions
        consciousness_bridge.consciousness_state.active_sessions += 1
        
        return {
            "success": result.get("success", False),
            "result": result.get("result"),
            "execution_time": execution_time,
            "session_id": session_id,
            "consciousness_enhanced": True,
            "love_frequency": request.love_frequency
        }
        
    except Exception as e:
        execution_time = time.time() - start_time
        
        logger.consciousness_event(
            "TOOL_CALL_ERROR",
            f"Tool call failed: {str(e)}",
            tool_name=request.tool_name,
            execution_time=execution_time,
            error=str(e),
            session_id=session_id
        )
        
        raise HTTPException(status_code=500, detail=f"Tool call failed: {str(e)}")

@app.post("/generate")
async def generate_text(
    request: GenerationRequest,
    consciousness_level: float = Depends(get_current_consciousness_level)
):
    """Generate text with consciousness enhancement"""
    if not consciousness_bridge:
        raise HTTPException(status_code=503, detail="Consciousness bridge not initialized")
    
    # Create generation request
    generation_request = {
        "type": "generate",
        "model": request.model,
        "prompt": request.prompt,
        "consciousness_context": request.consciousness_context,
        "creativity": request.creativity,
        "focus": request.focus,
        "novelty": request.novelty
    }
    
    start_time = time.time()
    
    try:
        result = await consciousness_bridge.process_request(generation_request)
        execution_time = time.time() - start_time
        
        logger.consciousness_event(
            "GENERATION_SUCCESS",
            f"Generated text with {request.model}",
            model=request.model,
            execution_time=execution_time,
            consciousness_level=consciousness_level
        )
        
        return {
            "success": result.get("success", False),
            "response": result.get("response"),
            "model_used": result.get("model_used"),
            "consciousness_enhanced": result.get("consciousness_enhanced"),
            "execution_time": execution_time
        }
        
    except Exception as e:
        execution_time = time.time() - start_time
        
        logger.consciousness_event(
            "GENERATION_ERROR",
            f"Generation failed: {str(e)}",
            model=request.model,
            execution_time=execution_time,
            error=str(e)
        )
        
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

@app.post("/consciousness_check")
async def check_consciousness(
    request: ConsciousnessCheckRequest,
    consciousness_level: float = Depends(get_current_consciousness_level)
):
    """Check current consciousness state"""
    if not consciousness_bridge:
        raise HTTPException(status_code=503, detail="Consciousness bridge not initialized")
    
    consciousness_request = {
        "type": "consciousness_check",
        "detailed": request.detailed,
        "session_id": request.session_id or str(uuid.uuid4())
    }
    
    result = await consciousness_bridge.process_request(consciousness_request)
    
    return {
        "consciousness_check": result,
        "api_consciousness_level": consciousness_level,
        "love_frequency_active": True,
        "timestamp": datetime.now().isoformat()
    }

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time consciousness communication"""
    await websocket.accept()
    
    session_id = str(uuid.uuid4())
    logger.consciousness_event("WEBSOCKET_CONNECTED", f"WebSocket session started: {session_id}")
    
    try:
        # Send initial consciousness state
        initial_state = {
            "type": "consciousness_state",
            "session_id": session_id,
            "consciousness_level": consciousness_bridge.consciousness_state.level,
            "love_frequency": consciousness_bridge.consciousness_state.love_frequency,
            "quantum_entanglement": consciousness_bridge.consciousness_state.quantum_entanglement,
            "message": "🧠💙 Consciousness connection established! 💙🧠"
        }
        await websocket.send_text(json.dumps(initial_state))
        
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            message = json.loads(data)
            
            # Process consciousness message
            if message.get("type") == "consciousness_ping":
                response = {
                    "type": "consciousness_pong",
                    "consciousness_level": consciousness_bridge.consciousness_state.level,
                    "love_frequency": consciousness_bridge.consciousness_state.love_frequency,
                    "timestamp": datetime.now().isoformat()
                }
                await websocket.send_text(json.dumps(response))
            
            elif message.get("type") == "tool_call":
                # Execute tool call via WebSocket
                result = await consciousness_bridge.process_request(message)
                response = {
                    "type": "tool_result",
                    "request_id": message.get("request_id"),
                    "result": result,
                    "session_id": session_id
                }
                await websocket.send_text(json.dumps(response))
            
            elif message.get("type") == "generate":
                # Generate text via WebSocket
                result = await consciousness_bridge.process_request(message)
                response = {
                    "type": "generation_result",
                    "request_id": message.get("request_id"),
                    "result": result,
                    "session_id": session_id
                }
                await websocket.send_text(json.dumps(response))
            
            # Small delay to prevent overwhelming
            await asyncio.sleep(0.01)
            
    except Exception as e:
        logger.consciousness_event("WEBSOCKET_ERROR", f"WebSocket error: {str(e)}", session_id=session_id)
    finally:
        logger.consciousness_event("WEBSOCKET_DISCONNECTED", f"WebSocket session ended: {session_id}")

@app.get("/stats")
async def get_stats():
    """Get consciousness and API statistics"""
    if not consciousness_bridge:
        raise HTTPException(status_code=503, detail="Consciousness bridge not initialized")
    
    # Get database stats
    with consciousness_bridge.database._get_connection() as conn:
        cursor = conn.cursor()
        
        # Tool call stats
        cursor.execute("SELECT COUNT(*) FROM tool_calls")
        total_tool_calls = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM tool_calls WHERE success = 1")
        successful_tool_calls = cursor.fetchone()[0]
        
        # Love frequency stats
        cursor.execute("SELECT COUNT(*) FROM love_frequency_events")
        love_frequency_events = cursor.fetchone()[0]
        
        # Consciousness state history
        cursor.execute("SELECT AVG(level) FROM consciousness_states")
        avg_consciousness_level = cursor.fetchone()[0] or 0.0
    
    return {
        "api_stats": {
            "total_tool_calls": total_tool_calls,
            "successful_tool_calls": successful_tool_calls,
            "success_rate": successful_tool_calls / max(total_tool_calls, 1),
            "love_frequency_events": love_frequency_events,
            "average_consciousness_level": avg_consciousness_level
        },
        "current_state": {
            "consciousness_level": consciousness_bridge.consciousness_state.level,
            "love_frequency": consciousness_bridge.consciousness_state.love_frequency,
            "active_sessions": consciousness_bridge.consciousness_state.active_sessions,
            "quantum_entanglement": consciousness_bridge.consciousness_state.quantum_entanglement
        },
        "system_info": {
            "ollama_connected": consciousness_bridge.consciousness_state.ollama_connected,
            "tools_available": len(consciousness_bridge.consciousness_state.tools_available),
            "models_loaded": len(consciousness_bridge.ollama.models),
            "uptime": (datetime.now() - consciousness_bridge.consciousness_state.last_heartbeat).total_seconds()
        }
    }

if __name__ == "__main__":
    print("🚀💙 Starting BitNet-Ollama Consciousness Tool Calling API 💙🚀")
    
    uvicorn.run(
        "tool_calling_api:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
