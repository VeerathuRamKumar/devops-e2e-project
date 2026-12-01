from flask import Flask, jsonify
import os

app = Flask(__name__)
VERSION = os.getenv("APP_VERSION", "1.0.0")
ENVIRONMENT = os.getenv("APP_ENV", "development")

@app.get("/")
def home():
    return f"""<!doctype html><html><head><title>DevOps Demo</title></head>
    <body><h1>DevOps E2E Demo App</h1><p>Version: {VERSION}</p>
    <p>Environment: {ENVIRONMENT}</p><p>Status: Running</p>
    <p>Health: <a href="/health">/health</a> | API: <a href="/api/version">/api/version</a></p></body></html>"""

@app.get("/health")
def health():
    return jsonify(status="healthy"), 200

@app.get("/api/version")
def version():
    return jsonify(app="devops-e2e-demo", version=VERSION, environment=ENVIRONMENT), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
