from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse
from .core import generate_random_int

app = FastAPI(title="QRNG Terminal", description="Dystopian Quantum Interface")

# The Sci-Fi Dystopian Frontend HTML & CSS
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>⚡ QUANTUM CORE INTERFACE ⚡</title>
    <link href="https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap" rel="stylesheet">
    <style>
        :root {
            --neon-green: #00ff66;
            --dark-void: #0a0f0d;
            --terminal-glow: rgba(0, 255, 102, 0.2);
            --crt-line: rgba(10, 15, 13, 0.15);
        }

        body {
            background-color: var(--dark-void);
            color: var(--neon-green);
            font-family: 'Share Tech Mono', monospace;
            margin: 0;
            padding: 20px;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            overflow: hidden;
            position: relative;
        }

        /* CRT Scanline Effect */
        body::before {
            content: " ";
            display: block;
            position: absolute;
            top: 0; left: 0; bottom: 0; right: 0;
            background: linear-gradient(rgba(18, 16, 16, 0) 50%, var(--crt-line) 50%), linear-gradient(90deg, rgba(255, 0, 0, 0.06), rgba(0, 255, 0, 0.02), rgba(0, 0, 255, 0.06));
            z-index: 10;
            background-size: 100% 4px, 6px 100%;
            pointer-events: none;
        }

        .terminal-container {
            border: 2px solid var(--neon-green);
            background: rgba(10, 25, 15, 0.8);
            box-shadow: 0 0 20px var(--terminal-glow), inset 0 0 15px var(--terminal-glow);
            width: 500px;
            padding: 30px;
            border-radius: 4px;
            position: relative;
        }

        .header {
            text-align: center;
            border-bottom: 2px dashed var(--neon-green);
            padding-bottom: 15px;
            margin-bottom: 25px;
            text-transform: uppercase;
            letter-spacing: 2px;
            text-shadow: 0 0 8px var(--neon-green);
        }

        .header h1 { margin: 0; font-size: 24px; }
        .status-tag { font-size: 12px; color: #ff3333; animation: blink 1.5s infinite; }

        .input-group {
            margin-bottom: 20px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        label { font-size: 18px; text-transform: uppercase; }
        
        input[type="number"] {
            background: transparent;
            border: 1px solid var(--neon-green);
            color: var(--neon-green);
            font-family: 'Share Tech Mono', monospace;
            font-size: 18px;
            padding: 5px 10px;
            width: 100px;
            text-align: center;
            outline: none;
            box-shadow: inset 0 0 5px var(--terminal-glow);
        }

        input:focus { box-shadow: 0 0 10px var(--neon-green), inset 0 0 5px var(--neon-green); }

        .fire-btn {
            width: 100%;
            background: transparent;
            border: 2px solid var(--neon-green);
            color: var(--neon-green);
            font-family: 'Share Tech Mono', monospace;
            font-size: 20px;
            padding: 12px;
            text-transform: uppercase;
            cursor: pointer;
            transition: all 0.3s ease;
            text-shadow: 0 0 5px var(--neon-green);
            box-shadow: 0 0 10px var(--terminal-glow);
        }

        .fire-btn:hover {
            background: var(--neon-green);
            color: var(--dark-void);
            box-shadow: 0 0 20px var(--neon-green);
            font-weight: bold;
        }

        .output-display {
            margin-top: 30px;
            border: 1px solid var(--neon-green);
            height: 100px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            background: rgba(0, 0, 0, 0.4);
            box-shadow: inset 0 0 10px rgba(0,0,0,0.8);
        }

        #result {
            font-size: 36px;
            font-weight: bold;
            text-shadow: 0 0 12px var(--neon-green);
        }

        #log { font-size: 14px; opacity: 0.7; margin-top: 5px; }

        @keyframes blink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.3; }
        }
    </style>
</head>
<body>

<div class="terminal-container">
    <div class="header">
        <h1>// QUANTUM_CORE_v0.1.0 //</h1>
        <div class="status-tag">⚠️ RESTRICTED ACCESS — SIMULATION MODE ACTIVE</div>
    </div>

    <div class="input-group">
        <label>MIN_RANGE_BOUND:</label>
        <input type="number" id="min_val" value="1">
    </div>
    
    <div class="input-group">
        <label>MAX_RANGE_BOUND:</label>
        <input type="number" id="max_val" value="100">
    </div>

    <button class="fire-btn" onclick="triggerQuantumCollapse()">INITIATE COGNITIVE COLLAPSE</button>

    <div class="output-display">
        <div id="result">--</div>
        <div id="log">AWAITING SYSTEM TRIGGER...</div>
    </div>
</div>

<script>
    async function triggerQuantumCollapse() {
        const resultDiv = document.getElementById('result');
        const logDiv = document.getElementById('log');
        const min = document.getElementById('min_val').value;
        const max = document.getElementById('max_val').value;

        resultDiv.innerText = "CRUNCHING...";
        logDiv.innerText = "MEASURING ENTAGLED QUBITS...";

        try {
            const response = await fetch(`/api/generate?min=${min}&max=${max}`);
            if (!response.ok) throw new Error("REJECTION SAMPLING FAILURE");
            
            const data = await response.json();
            
            // Artificial tiny delay to make it feel like real computing machinery
            setTimeout(() => {
                resultDiv.innerText = `🎲 ${data.result}`;
                logDiv.innerText = `SUCCESS // MATRIX COLLAPSED ON BOUNDS [${min}, ${max}]`;
            }, 400);

        } catch (error) {
            resultDiv.innerText = "ERR_400";
            logDiv.innerText = "CRITICAL FAILURE: INVALID BOUNDS ENTERED.";
        }
    }
</script>

</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
def serve_home():
    """Serves the interactive dystopian user interface."""
    return HTML_CONTENT

@app.get("/api/generate")
def generate_api(min: int = Query(0), max: int = Query(100)):
    """API endpoint that feeds the frontend true quantum numbers."""
    if min >= max:
        raise HTTPException(status_code=400, detail="Minimum must be less than maximum")
    try:
        number = generate_random_int(min, max)
        return {"min": min, "max": max, "result": number}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))