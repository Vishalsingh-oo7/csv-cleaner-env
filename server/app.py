import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import CSVCleanAction, CSVCleanObservation
from openenv.core.env_server import create_app
from server.environment import CSVCleanerEnvironment
from fastapi.responses import HTMLResponse

app = create_app(
    CSVCleanerEnvironment,
    CSVCleanAction,
    CSVCleanObservation,
    env_name="csv-cleaner-env",
)

@app.get("/", response_class=HTMLResponse)
def homepage():
    return """
    <html>
    <head>
        <title>CSV Cleaner Environment</title>
        <style>
            body { font-family: Arial, sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; background: #f5f5f5; }
            h1 { color: #2ecc71; }
            .card { background: white; padding: 20px; border-radius: 10px; margin: 15px 0; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
            .endpoint { background: #2c3e50; color: #2ecc71; padding: 8px 15px; border-radius: 5px; font-family: monospace; margin: 5px 0; }
            .badge { background: #2ecc71; color: white; padding: 3px 10px; border-radius: 20px; font-size: 12px; }
            table { width: 100%; border-collapse: collapse; }
            th { background: #2c3e50; color: white; padding: 10px; text-align: left; }
            td { padding: 10px; border-bottom: 1px solid #eee; }
        </style>
    </head>
    <body>
        <h1>🧹 CSV Cleaner Environment</h1>
        <p>An <strong>OpenEnv</strong> environment where AI agents learn to fix messy real-world CSV data.</p>

        <div class="card">
            <h2>📊 Environment Status</h2>
            <p>Status: <span class="badge">✅ Running</span></p>
            <p>Framework: <span class="badge">OpenEnv</span></p>
            <p>Built by: <span class="badge">Vishal Singh</span></p>
        </div>

        <div class="card">
            <h2>🎯 Tasks</h2>
            <table>
                <tr><th>Task</th><th>Difficulty</th><th>Description</th></tr>
                <tr><td>Easy</td><td>⭐</td><td>Fix missing values in employee dataset</td></tr>
                <tr><td>Medium</td><td>⭐⭐</td><td>Fix duplicates, type errors in product dataset</td></tr>
                <tr><td>Hard</td><td>⭐⭐⭐</td><td>Full multi-issue transaction dataset cleaning</td></tr>
            </table>
        </div>

        <div class="card">
            <h2>🔌 API Endpoints</h2>
            <div class="endpoint">GET  /health — Health check</div>
            <div class="endpoint">GET  /metadata — Environment info</div>
            <div class="endpoint">POST /reset — Start new episode</div>
            <div class="endpoint">POST /step — Submit cleaned CSV</div>
            <div class="endpoint">GET  /state — Current state</div>
            <div class="endpoint">GET  /schema — Action/Observation schema</div>
        </div>

        <div class="card">
            <h2>🚀 Quick Start</h2>
            <pre style="background:#2c3e50;color:#2ecc71;padding:15px;border-radius:5px;overflow-x:auto;">
from client import CSVCleanerEnv
from models import CSVCleanAction

async with CSVCleanerEnv(
    base_url="https://vishalsinghoo7-csv-cleaner-env.hf.space"
) as env:
    result = await env.reset(task_id="easy")
    print(result.observation.dirty_csv)
            </pre>
        </div>
    </body>
    </html>
    """

def main():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()