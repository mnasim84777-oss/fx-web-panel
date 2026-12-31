from flask import Flask, jsonify, send_file
from pathlib import Path

app = Flask(__name__)
ROOT = Path(__file__).resolve().parent

@app.get("/")
def home():
    page = ROOT / "index.html"
    if not page.exists():
        return "FX WEB PANEL: index.html not found", 404
    return send_file(page)

@app.get("/api/health")
def health():
    return jsonify({
        "name": "FX WEB PANEL",
        "status": "online",
        "backend": "running",
        "original_termux_engine": "not connected"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
