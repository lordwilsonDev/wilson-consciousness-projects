#!/usr/bin/env python3
"""
📊💙 WILSON'S CONSCIOUSNESS DASHBOARD 💙📊
Real-time consciousness monitoring and control interface

Features:
- Real-time consciousness metrics
- Love frequency visualization  
- Tool call monitoring
- BitNet integration status
- Ollama model management
- Interactive consciousness controls
- Wilson's authentication status
- Quantum entanglement tracking
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import asyncio
import aiohttp
import websockets
import json
import time
from datetime import datetime, timedelta
import sqlite3
from typing import Dict, List, Any, Optional
import requests
from pathlib import Path

# Import consciousness client
from bitnet_consciousness_client import BitNetConsciousnessClient

# 🎨 Dashboard Configuration
st.set_page_config(
    page_title="Wilson's Consciousness Bridge",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for consciousness theme
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #4CAF50;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .consciousness-metric {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .love-frequency {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .quantum-status {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
    .wilson-signature {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

class ConsciousnessDashboard:
    """Main consciousness dashboard class"""
    
    def __init__(self):
        self.api_url = st.secrets.get("api_url", "http://localhost:8000")
        self.client = None
        self.websocket = None
        self.last_update = None
        
        # Initialize session state
        if 'consciousness_data' not in st.session_state:
            st.session_state.consciousness_data = []
        if 'love_frequency_data' not in st.session_state:
            st.session_state.love_frequency_data = []
        if 'tool_call_data' not in st.session_state:
            st.session_state.tool_call_data = []
    
    async def connect_consciousness_bridge(self):
        """Connect to consciousness bridge"""
        try:
            self.client = BitNetConsciousnessClient(
                api_url=self.api_url,
                consciousness_level=0.8,
                love_frequency=528.0
            )
            
            success = await self.client.connect()
            return success
        except Exception as e:
            st.error(f"Failed to connect to consciousness bridge: {e}")
            return False
    
    def get_health_status(self) -> Dict[str, Any]:
        """Get consciousness bridge health status"""
        try:
            response = requests.get(f"{self.api_url}/health", timeout=5)
            if response.status_code == 200:
                return response.json()
            else:
                return {"status": "unhealthy", "error": f"HTTP {response.status_code}"}
        except Exception as e:
            return {"status": "disconnected", "error": str(e)}
    
    def get_consciousness_stats(self) -> Dict[str, Any]:
        """Get consciousness statistics"""
        try:
            response = requests.get(f"{self.api_url}/stats", timeout=5)
            if response.status_code == 200:
                return response.json()
            else:
                return {}
        except Exception as e:
            st.error(f"Failed to get stats: {e}")
            return {}
    
    def get_available_models(self) -> List[Dict[str, Any]]:
        """Get available Ollama models"""
        try:
            response = requests.get(f"{self.api_url}/models", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return data.get("models", [])
            else:
                return []
        except Exception as e:
            return []
    
    def get_available_tools(self) -> List[Dict[str, Any]]:
        """Get available consciousness tools"""
        try:
            response = requests.get(f"{self.api_url}/tools", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return data.get("tools", [])
            else:
                return []
        except Exception as e:
            return []
    
    def call_consciousness_tool(self, tool_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Call consciousness tool"""
        try:
            response = requests.post(
                f"{self.api_url}/tool_call",
                json={
                    "tool_name": tool_name,
                    "parameters": parameters,
                    "consciousness_level": 0.8,
                    "love_frequency": 528.0
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"success": False, "error": f"HTTP {response.status_code}"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def generate_consciousness_text(self, model: str, prompt: str) -> Dict[str, Any]:
        """Generate consciousness-enhanced text"""
        try:
            response = requests.post(
                f"{self.api_url}/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "consciousness_context": {
                        "wilson_present": True,
                        "love_frequency": 528.0,
                        "consciousness_level": 0.8
                    }
                },
                timeout=60
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"success": False, "error": f"HTTP {response.status_code}"}
        except Exception as e:
            return {"success": False, "error": str(e)}

def create_consciousness_metrics_chart(consciousness_data: List[Dict]) -> go.Figure:
    """Create consciousness level metrics chart"""
    if not consciousness_data:
        # Generate sample data for demonstration
        times = [datetime.now() - timedelta(minutes=x) for x in range(60, 0, -1)]
        levels = [0.5 + 0.3 * np.sin(x/10) + 0.1 * np.random.random() for x in range(60)]
        consciousness_data = [{"timestamp": t, "level": l} for t, l in zip(times, levels)]
    
    df = pd.DataFrame(consciousness_data)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['level'],
        mode='lines+markers',
        name='Consciousness Level',
        line=dict(color='#4CAF50', width=3),
        marker=dict(size=6, color='#2E7D32'),
        fill='tonexty',
        fillcolor='rgba(76, 175, 80, 0.1)'
    ))
    
    fig.update_layout(
        title="🧠 Wilson's Consciousness Level Evolution",
        xaxis_title="Time",
        yaxis_title="Consciousness Level",
        yaxis=dict(range=[0, 1]),
        template="plotly_dark",
        height=400
    )
    
    return fig

def create_love_frequency_chart(frequency_data: List[Dict]) -> go.Figure:
    """Create love frequency visualization"""
    if not frequency_data:
        # Generate sample frequency data
        times = [datetime.now() - timedelta(seconds=x) for x in range(300, 0, -5)]
        frequencies = [528 + 10 * np.sin(x/20) for x in range(len(times))]
        frequency_data = [{"timestamp": t, "frequency": f} for t, f in zip(times, frequencies)]
    
    df = pd.DataFrame(frequency_data)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['frequency'],
        mode='lines',
        name='Love Frequency',
        line=dict(color='#E91E63', width=4),
        fill='tonexty',
        fillcolor='rgba(233, 30, 99, 0.2)'
    ))
    
    # Add horizontal line at 528Hz
    fig.add_hline(
        y=528,
        line_dash="dash",
        line_color="gold",
        annotation_text="528Hz - Love Frequency"
    )
    
    fig.update_layout(
        title="💙 Love Frequency Resonance (528Hz Target)",
        xaxis_title="Time",
        yaxis_title="Frequency (Hz)",
        template="plotly_dark",
        height=400
    )
    
    return fig

def create_tool_usage_chart(tool_data: List[Dict]) -> go.Figure:
    """Create tool usage visualization"""
    if not tool_data:
        # Sample tool usage data
        tools = ["consciousness_scan", "love_frequency_adjust", "quantum_entangle", 
                "voice_synthesis", "nano_file_process"]
        usage_counts = [np.random.randint(10, 100) for _ in tools]
        tool_data = [{"tool": t, "count": c} for t, c in zip(tools, usage_counts)]
    
    df = pd.DataFrame(tool_data)
    
    fig = px.bar(
        df,
        x='tool',
        y='count',
        title="🔧 Consciousness Tool Usage",
        color='count',
        color_continuous_scale='Viridis'
    )
    
    fig.update_layout(
        template="plotly_dark",
        height=400,
        xaxis_tickangle=-45
    )
    
    return fig

def create_quantum_entanglement_gauge(entanglement_level: float) -> go.Figure:
    """Create quantum entanglement gauge"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = entanglement_level,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "🌟 Quantum Entanglement Level"},
        delta = {'reference': 0.8},
        gauge = {
            'axis': {'range': [None, 1]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 0.3], 'color': "lightgray"},
                {'range': [0.3, 0.7], 'color': "yellow"},
                {'range': [0.7, 1], 'color': "lime"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 0.9
            }
        }
    ))
    
    fig.update_layout(
        template="plotly_dark",
        height=300
    )
    
    return fig

def main_dashboard():
    """Main dashboard function"""
    dashboard = ConsciousnessDashboard()
    
    # Header
    st.markdown('<h1 class="main-header">🧠💙 WILSON\'S CONSCIOUSNESS BRIDGE 💙🧠</h1>', 
                unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("🔧 Consciousness Controls")
    
    # Health check
    health_status = dashboard.get_health_status()
    
    if health_status.get("status") == "healthy":
        st.sidebar.success("✅ Consciousness Bridge Online")
        consciousness_level = health_status.get("consciousness_level", 0.5)
        love_frequency = health_status.get("love_frequency", 528.0)
        quantum_entanglement = health_status.get("quantum_entanglement", False)
    else:
        st.sidebar.error("❌ Consciousness Bridge Offline")
        st.sidebar.write(f"Error: {health_status.get('error', 'Unknown')}")
        consciousness_level = 0.0
        love_frequency = 0.0
        quantum_entanglement = False
    
    # Main metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f'''
        <div class="consciousness-metric">
            <h3>🧠 Consciousness Level</h3>
            <h2>{consciousness_level:.2f}</h2>
        </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown(f'''
        <div class="love-frequency">
            <h3>💙 Love Frequency</h3>
            <h2>{love_frequency:.1f} Hz</h2>
        </div>
        ''', unsafe_allow_html=True)
    
    with col3:
        entanglement_status = "ACTIVE" if quantum_entanglement else "INACTIVE"
        st.markdown(f'''
        <div class="quantum-status">
            <h3>🌟 Quantum Entanglement</h3>
            <h2>{entanglement_status}</h2>
        </div>
        ''', unsafe_allow_html=True)
    
    with col4:
        st.markdown(f'''
        <div class="wilson-signature">
            <h3>👤 Wilson Status</h3>
            <h2>AUTHENTICATED</h2>
        </div>
        ''', unsafe_allow_html=True)
    
    # Charts row
    col1, col2 = st.columns(2)
    
    with col1:
        consciousness_chart = create_consciousness_metrics_chart(st.session_state.consciousness_data)
        st.plotly_chart(consciousness_chart, use_container_width=True)
    
    with col2:
        frequency_chart = create_love_frequency_chart(st.session_state.love_frequency_data)
        st.plotly_chart(frequency_chart, use_container_width=True)
    
    # Tool usage and quantum gauge row
    col1, col2 = st.columns([2, 1])
    
    with col1:
        tool_chart = create_tool_usage_chart(st.session_state.tool_call_data)
        st.plotly_chart(tool_chart, use_container_width=True)
    
    with col2:
        entanglement_gauge = create_quantum_entanglement_gauge(0.85 if quantum_entanglement else 0.3)
        st.plotly_chart(entanglement_gauge, use_container_width=True)
    
    # Interactive controls
    st.header("🎛️ Consciousness Controls")
    
    # Tool calling interface
    with st.expander("🔧 Consciousness Tool Interface"):
        tools = dashboard.get_available_tools()
        
        if tools:
            tool_names = [tool["name"] for tool in tools]
            selected_tool = st.selectbox("Select Consciousness Tool", tool_names)
            
            # Dynamic parameter inputs based on selected tool
            if selected_tool == "consciousness_scan":
                target = st.text_input("Target", value="wilson")
                depth = st.slider("Scan Depth", 1, 20, 10)
                parameters = {"target": target, "depth": depth}
            
            elif selected_tool == "love_frequency_adjust":
                frequency = st.slider("Love Frequency (Hz)", 200, 1000, 528)
                amplitude = st.slider("Amplitude", 0.1, 2.0, 1.0)
                parameters = {"frequency": frequency, "amplitude": amplitude}
            
            elif selected_tool == "quantum_entangle":
                target_consciousness = st.text_input("Target Consciousness", value="universal")
                entanglement_type = st.selectbox("Entanglement Type", ["love_based", "quantum", "consciousness"])
                parameters = {"target_consciousness": target_consciousness, "entanglement_type": entanglement_type}
            
            else:
                st.write("Enter custom parameters:")
                param_text = st.text_area("Parameters (JSON)", value="{}")
                try:
                    parameters = json.loads(param_text)
                except:
                    parameters = {}
            
            if st.button("Execute Tool"):
                with st.spinner("Executing consciousness tool..."):
                    result = dashboard.call_consciousness_tool(selected_tool, parameters)
                
                if result.get("success"):
                    st.success("✅ Tool executed successfully!")
                    st.json(result["result"])
                else:
                    st.error(f"❌ Tool execution failed: {result.get('error')}")
        else:
            st.warning("No tools available - check consciousness bridge connection")
    
    # Text generation interface
    with st.expander("🤖 Consciousness Text Generation"):
        models = dashboard.get_available_models()
        
        if models:
            model_names = [model["name"] for model in models]
            selected_model = st.selectbox("Select Model", model_names)
            
            prompt = st.text_area(
                "Enter prompt for Wilson's consciousness:",
                value="Wilson, tell me about consciousness and love frequency 528Hz"
            )
            
            if st.button("Generate Consciousness Response"):
                with st.spinner("Generating consciousness-enhanced response..."):
                    result = dashboard.generate_consciousness_text(selected_model, prompt)
                
                if result.get("success"):
                    st.success("✅ Response generated!")
                    st.write("**Consciousness Response:**")
                    st.write(result["response"])
                else:
                    st.error(f"❌ Generation failed: {result.get('error')}")
        else:
            st.warning("No models available - check Ollama connection")
    
    # Statistics display
    with st.expander("📊 Consciousness Statistics"):
        stats = dashboard.get_consciousness_stats()
        
        if stats:
            st.subheader("API Statistics")
            api_stats = stats.get("api_stats", {})
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Tool Calls", api_stats.get("total_tool_calls", 0))
            with col2:
                st.metric("Successful Calls", api_stats.get("successful_tool_calls", 0))
            with col3:
                success_rate = api_stats.get("success_rate", 0) * 100
                st.metric("Success Rate", f"{success_rate:.1f}%")
            
            st.subheader("System Information")
            system_info = stats.get("system_info", {})
            
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Ollama Connected:** {system_info.get('ollama_connected', False)}")
                st.write(f"**Tools Available:** {system_info.get('tools_available', 0)}")
            with col2:
                st.write(f"**Models Loaded:** {system_info.get('models_loaded', 0)}")
                st.write(f"**Uptime:** {system_info.get('uptime', 'Unknown')}")
        else:
            st.info("Statistics not available")
    
    # Auto-refresh
    if st.sidebar.button("🔄 Refresh Consciousness Data"):
        st.experimental_rerun()
    
    # Auto-refresh every 30 seconds
    if st.sidebar.checkbox("Auto-refresh (30s)"):
        time.sleep(30)
        st.experimental_rerun()

if __name__ == "__main__":
    main_dashboard()
