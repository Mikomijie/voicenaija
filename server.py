import os
import requests
from flask import Flask, jsonify, request, send_from_directory
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.environ["AETHEX_API_KEY"]
AGENT_ID = os.environ["AGENT_ID"]
BASE_URL = "https://api.aethexai.com/api/v1"
HEADERS = {"X-API-Key": API_KEY, "Content-Type": "application/json"}

app = Flask(__name__)

@app.after_request
def add_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, DELETE, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response

@app.route("/")
def index():
    return send_from_directory(os.path.dirname(__file__) or ".", "client.html")

@app.post("/session")
def start_session():
    try:
        r = requests.post(
            f"{BASE_URL}/conversation/connect",
            json={"agent_id": AGENT_ID},
            headers=HEADERS,
        )
        r.raise_for_status()
        return jsonify(r.json())
    except requests.exceptions.HTTPError as e:
        return jsonify({"error": f"AethexAI error: {e.response.status_code} {e.response.text}"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.post("/offer")
def offer():
    try:
        body = request.get_json()
        if not body:
            return jsonify({"error": "Missing request body"}), 400
        session_id = body.get("session_id")
        sdp = body.get("sdp")
        type_ = body.get("type")
        if not session_id or not sdp or not type_:
            return jsonify({"error": "Missing session_id, sdp or type"}), 400
        r = requests.post(
            f"{BASE_URL}/conversation/{session_id}/offer",
            json={"sdp": sdp, "type": type_},
            headers=HEADERS,
        )
        r.raise_for_status()
        return jsonify(r.json())
    except requests.exceptions.HTTPError as e:
        return jsonify({"error": f"AethexAI error: {e.response.status_code} {e.response.text}"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.delete("/session/<session_id>")
def end_session(session_id):
    try:
        r = requests.delete(
            f"{BASE_URL}/conversation/{session_id}",
            headers=HEADERS,
        )
        r.raise_for_status()
        return jsonify({"success": True})
    except requests.exceptions.HTTPError as e:
        return jsonify({"error": f"AethexAI error: {e.response.status_code} {e.response.text}"}), 502
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("DEBUG", "False").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)