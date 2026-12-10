
import os
from flask import Flask, request, jsonify

app = Flask(__name__)

VIP_KEY = os.environ.get("VIP_KEY", "")

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "server": "JOKER VIP",
        "status": "online"
    })

@app.route("/check", methods=["POST"])
def check_key():
    data = request.get_json(silent=True) or {}
    key = data.get("key", "")

    if VIP_KEY and key == VIP_KEY:
        return jsonify({"status": "success"})

    return jsonify({"status": "error"}), 401

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
  
