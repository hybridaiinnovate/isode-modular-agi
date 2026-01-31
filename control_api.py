from fastapi import FastAPI, HTTPException, Request, Depends, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import threading
import os
import json
from typing import Optional, List, Set
from dotenv import load_dotenv
import glob
import asyncio
from datetime import datetime

load_dotenv()

security = HTTPBearer()

_app = FastAPI(title="Isode Control API")

# Prometheus metrics
shutdown_requests = Counter('isode_shutdown_requests_total', 'Total shutdown requests')
heartbeat_pings = Counter('isode_heartbeat_pings_total', 'Total heartbeat pings')

# WebSocket connections manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.add(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.discard(websocket)
    
    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                pass

manager = ConnectionManager()

# System state cache
_system_state = {
    'cycles_completed': 0,
    'last_update': None,
    'expansion_nodes': 0,
    'core_iterations': 0,
    'memory_iterations': 0,
    'agency': 0.0,
    'entropy': 0.0,
    'uptime': 0.0,
    'cache_efficiency': 0.0
}

# System logs buffer
_system_logs: List[dict] = []
_max_logs = 500
_logs_lock = threading.Lock()

def get_killfile():
    return os.getenv('KILL_SWITCH_FILE', 'RUN.KILL')


def verify_token(creds: HTTPAuthorizationCredentials = Depends(security)):
    CONTROL_TOKEN = os.getenv('CONTROL_API_TOKEN')
    if CONTROL_TOKEN is None:
        raise HTTPException(status_code=500, detail="Control token not configured")
    if creds.scheme.lower() != 'bearer' or creds.credentials != CONTROL_TOKEN:
        raise HTTPException(status_code=401, detail="Invalid token")
    return True


@_app.get('/status')
async def status():
    k = get_killfile()
    return {
        'status': 'running',
        'killfile': os.path.exists(k)
    }


@_app.post('/shutdown')
async def shutdown(request: Request, valid: bool = Depends(verify_token)):
    shutdown_requests.inc()
    # Create kill file as graceful shutdown trigger
    k = get_killfile()
    with open(k, 'w') as f:
        f.write('shutdown requested')
    return JSONResponse({'status': 'shutdown_requested'})


@_app.post('/pause')
async def pause(request: Request, valid: bool = Depends(verify_token)):
    # Write a pause file
    k = get_killfile()
    with open(k + '.pause', 'w') as f:
        f.write('pause requested')
    return JSONResponse({'status': 'paused'})


@_app.post('/resume')
async def resume(request: Request, valid: bool = Depends(verify_token)):
    # Remove pause file if exists
    pausefile = get_killfile() + '.pause'
    if os.path.exists(pausefile):
        os.remove(pausefile)
    return JSONResponse({'status': 'resumed'})


@_app.get('/metrics')
async def metrics():
    return JSONResponse(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)


@_app.get('/logs')
async def get_logs(limit: int = 50):
    """Fetch recent decision trace logs"""
    try:
        traces = sorted(glob.glob('logs/omega_decision_trace_*.json'), reverse=True)[:limit]
        logs = []
        for trace_file in traces:
            try:
                with open(trace_file, 'r') as f:
                    logs.append(json.load(f))
            except:
                pass
        return {'logs': logs, 'count': len(logs)}
    except Exception as e:
        return {'logs': [], 'count': 0, 'error': str(e)}


@_app.get('/dashboard')
async def dashboard():
    """Serve the dashboard HTML"""
    html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Isode Omega Dashboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0f0f1e 0%, #1a1a3e 100%);
            color: #e0e0ff;
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
        .header {
            text-align: center;
            margin-bottom: 40px;
            border-bottom: 2px solid #00ff88;
            padding-bottom: 20px;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
            color: #00ff88;
            text-shadow: 0 0 20px rgba(0, 255, 136, 0.5);
        }
        
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .card {
            background: rgba(30, 30, 60, 0.8);
            border: 1px solid #00ff88;
            border-radius: 10px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0, 255, 136, 0.1);
            transition: all 0.3s ease;
        }
        
        .card:hover {
            box-shadow: 0 8px 25px rgba(0, 255, 136, 0.2);
            border-color: #00ffff;
        }
        
        .card h2 {
            color: #00ffff;
            margin-bottom: 15px;
            font-size: 1.3em;
        }
        
        .metric {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 0;
            border-bottom: 1px solid rgba(0, 255, 136, 0.2);
        }
        
        .metric:last-child {
            border-bottom: none;
        }
        
        .metric-value {
            color: #00ff88;
            font-weight: bold;
            font-size: 1.1em;
        }
        
        .controls {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            margin-top: 20px;
        }
        
        button {
            flex: 1;
            min-width: 100px;
            padding: 12px 20px;
            border: 2px solid #00ff88;
            background: rgba(0, 255, 136, 0.1);
            color: #00ff88;
            border-radius: 5px;
            cursor: pointer;
            font-weight: bold;
            transition: all 0.3s ease;
            font-size: 0.9em;
        }
        
        button:hover {
            background: rgba(0, 255, 136, 0.3);
            box-shadow: 0 0 15px rgba(0, 255, 136, 0.3);
            transform: translateY(-2px);
        }
        
        button.danger {
            border-color: #ff0055;
            color: #ff0055;
            background: rgba(255, 0, 85, 0.1);
        }
        
        button.danger:hover {
            background: rgba(255, 0, 85, 0.3);
            box-shadow: 0 0 15px rgba(255, 0, 85, 0.3);
        }
        
        .status-indicator {
            display: inline-block;
            width: 12px;
            height: 12px;
            border-radius: 50%;
            margin-right: 8px;
            animation: pulse 2s infinite;
        }
        
        .status-running {
            background: #00ff88;
            box-shadow: 0 0 10px #00ff88;
        }
        
        .status-paused {
            background: #ffaa00;
            box-shadow: 0 0 10px #ffaa00;
        }
        
        .status-stopped {
            background: #ff0055;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        
        .logs-container {
            margin-top: 30px;
        }
        
        .log-entry {
            background: rgba(20, 20, 40, 0.8);
            border-left: 3px solid #00ff88;
            padding: 15px;
            margin-bottom: 10px;
            border-radius: 5px;
            max-height: 200px;
            overflow-y: auto;
        }
        
        .log-timestamp {
            color: #00ffff;
            font-size: 0.9em;
            margin-bottom: 5px;
        }
        
        .log-content {
            color: #e0e0ff;
            font-family: monospace;
            font-size: 0.85em;
            white-space: pre-wrap;
            word-break: break-word;
        }
        
        .loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(0, 255, 136, 0.3);
            border-top: 3px solid #00ff88;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        .error-message {
            color: #ff0055;
            padding: 10px;
            background: rgba(255, 0, 85, 0.1);
            border-left: 3px solid #ff0055;
            border-radius: 5px;
            margin-top: 10px;
        }
        
        .success-message {
            color: #00ff88;
            padding: 10px;
            background: rgba(0, 255, 136, 0.1);
            border-left: 3px solid #00ff88;
            border-radius: 5px;
            margin-top: 10px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>⚛️ Isode Omega Control Dashboard</h1>
            <p>Real-time AGI System Monitoring & Control</p>
        </div>
        
        <div class="grid">
            <!-- Status Card -->
            <div class="card">
                <h2>System Status</h2>
                <div class="metric">
                    <span>Status</span>
                    <span>
                        <span class="status-indicator status-running"></span>
                        <span id="status">Connecting...</span>
                    </span>
                </div>
                <div class="metric">
                    <span>Control API</span>
                    <span id="api-status">Checking...</span>
                </div>
                <div class="metric">
                    <span>Last Cycle</span>
                    <span id="last-cycle">-</span>
                </div>
                <div class="controls">
                    <button onclick="pauseSystem()">⏸ Pause</button>
                    <button onclick="resumeSystem()">▶ Resume</button>
                    <button onclick="checkStatus()">🔄 Refresh</button>
                    <button class="danger" onclick="shutdownSystem()">⏹ Shutdown</button>
                </div>
                <div id="message"></div>
            </div>
            
            <!-- Metrics Card -->
            <div class="card">
                <h2>Cycle Metrics</h2>
                <div class="metric">
                    <span>Core Iterations</span>
                    <span class="metric-value" id="core-iter">-</span>
                </div>
                <div class="metric">
                    <span>Memory Evolution</span>
                    <span class="metric-value" id="memory-iter">-</span>
                </div>
                <div class="metric">
                    <span>Expansion Nodes</span>
                    <span class="metric-value" id="expansion-nodes">-</span>
                </div>
                <div class="metric">
                    <span>Total Cycles</span>
                    <span class="metric-value" id="total-cycles">-</span>
                </div>
            </div>
            
            <!-- Decision Trace Info -->
            <div class="card">
                <h2>Decision Traces</h2>
                <div class="metric">
                    <span>Total Traces</span>
                    <span class="metric-value" id="trace-count">-</span>
                </div>
                <div class="metric">
                    <span>Memory Store</span>
                    <span id="store-status">-</span>
                </div>
                <button onclick="loadLogs()" style="width: 100%; margin-top: 15px;">📊 Load Logs</button>
            </div>
        </div>
        
        <!-- Logs Section -->
        <div class="logs-container card">
            <h2>📋 Recent Decision Traces</h2>
            <div id="logs-content">
                <p>Click "Load Logs" to fetch recent decision traces...</p>
            </div>
        </div>
    </div>
    
    <script>
        const TOKEN = '4b3d6a98b9a24c2a9c3d5c7a8e1f2b45';
        const API_BASE = 'http://localhost:8000';
        
        // Auto-refresh status every 5 seconds
        setInterval(checkStatus, 5000);
        
        async function apiCall(endpoint, method = 'GET', showMessage = true) {
            try {
                const options = {
                    method,
                    headers: {
                        'Authorization': `Bearer ${TOKEN}`,
                        'Content-Type': 'application/json'
                    }
                };
                
                const response = await fetch(`${API_BASE}${endpoint}`, options);
                
                if (!response.ok) {
                    throw new Error(`API Error: ${response.status}`);
                }
                
                return await response.json();
            } catch (error) {
                if (showMessage) {
                    showError(error.message);
                }
                console.error(error);
                return null;
            }
        }
        
        async function checkStatus() {
            const result = await apiCall('/status', 'GET', false);
            if (result) {
                document.getElementById('status').textContent = result.status;
                document.getElementById('api-status').textContent = '🟢 Online';
                document.getElementById('last-cycle').textContent = new Date().toLocaleTimeString();
                
                // Fetch logs count
                const logsResult = await apiCall('/logs?limit=1', 'GET', false);
                if (logsResult && logsResult.logs.length > 0) {
                    document.getElementById('trace-count').textContent = logsResult.count;
                    const latest = logsResult.logs[0];
                    if (latest.result) {
                        document.getElementById('core-iter').textContent = 
                            latest.result.core_iterations || '-';
                        document.getElementById('memory-iter').textContent = 
                            latest.result.memory_evolution_iterations || '-';
                        document.getElementById('expansion-nodes').textContent = 
                            latest.result.expansion_nodes || '-';
                    }
                }
            } else {
                document.getElementById('api-status').textContent = '🔴 Offline';
            }
        }
        
        async function pauseSystem() {
            const result = await apiCall('/pause', 'POST');
            if (result && result.status === 'paused') {
                showSuccess('System paused successfully');
            }
        }
        
        async function resumeSystem() {
            const result = await apiCall('/resume', 'POST');
            if (result && result.status === 'resumed') {
                showSuccess('System resumed successfully');
            }
        }
        
        async function shutdownSystem() {
            if (confirm('Are you sure you want to shutdown the AGI system? This will gracefully terminate all cycles.')) {
                const result = await apiCall('/shutdown', 'POST');
                if (result && result.status === 'shutdown_requested') {
                    showSuccess('Shutdown requested. System will terminate gracefully.');
                    setTimeout(() => {
                        document.getElementById('status').textContent = 'Shutting down...';
                    }, 1000);
                }
            }
        }
        
        async function loadLogs() {
            document.getElementById('logs-content').innerHTML = '<div class="loading"></div> Loading...';
            const result = await apiCall('/logs?limit=20');
            
            if (result && result.logs) {
                let html = '';
                result.logs.forEach((log, idx) => {
                    const timestamp = log.timestamp || 'N/A';
                    const content = JSON.stringify(log, null, 2);
                    html += `
                        <div class="log-entry">
                            <div class="log-timestamp">Trace #${idx + 1} | ${timestamp}</div>
                            <div class="log-content">${content}</div>
                        </div>
                    `;
                });
                document.getElementById('logs-content').innerHTML = html;
                document.getElementById('store-status').textContent = '✅ Active';
                document.getElementById('total-cycles').textContent = result.count;
            } else {
                document.getElementById('logs-content').innerHTML = 
                    '<p style="color: #ff0055;">Failed to load logs. Check API connection.</p>';
            }
        }
        
        function showSuccess(message) {
            const msgEl = document.getElementById('message');
            msgEl.innerHTML = `<div class="success-message">${message}</div>`;
            setTimeout(() => {
                msgEl.innerHTML = '';
            }, 3000);
        }
        
        function showError(message) {
            const msgEl = document.getElementById('message');
            msgEl.innerHTML = `<div class="error-message">${message}</div>`;
            setTimeout(() => {
                msgEl.innerHTML = '';
            }, 3000);
        }
        
        // Initial status check
        checkStatus();
    </script>
</body>
</html>
    """
    return HTMLResponse(content=html)



def start_control_api(host: str = '0.0.0.0', port: int = 8000):
    import uvicorn

    def _run():
        uvicorn.run(_app, host=host, port=port, log_level='info')

    thread = threading.Thread(target=_run, daemon=True)
    thread.start()
    return thread
