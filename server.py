import os
import requests
from flask import Flask, jsonify, request, send_from_directory

API_KEY = os.environ["AETHEX_API_KEY"]
AGENT_ID = os.environ["AGENT_ID"]
BASE_URL = "https://api.aethexai.com/api/v1"
HEADERS = {"X-API-Key": API_KEY, "Content-Type": "application/json"}

app = Flask(__name__)

@app.after_request
def add_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, PATCH, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response

@app.route("/")
def index():
    return send_from_directory(os.path.dirname(__file__) or ".", "client.html")

@app.post("/session")
def start_session():
    r = requests.post(
        f"{BASE_URL}/conversation/connect",
        json={"agent_id": AGENT_ID},
        headers=HEADERS,
    )
    r.raise_for_status()
    return jsonify(r.json())

@app.post("/offer")
def offer():
    body = request.get_json()
    session_id = body.get("session_id")
    r = requests.post(
        f"{BASE_URL}/conversation/{session_id}/offer",
        json={"sdp": body["sdp"], "type": body["type"]},
        headers=HEADERS,
    )
    r.raise_for_status()
    return jsonify(r.json())

if __name__ == "__main__":
    app.run(port=5000, debug=True)