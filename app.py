from flask import Flask, request, jsonify, send_file
from datetime import datetime
from pathlib import Path

app = Flask(__name__)

reports = []

BASE_DIR = Path(__file__).resolve().parent

@app.route("/")
def home():
    return send_file(BASE_DIR / "index.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid report"}), 400

    report = {
        "device": data,
        "time": datetime.now().isoformat()
    }

    reports.append(report)

    print("\n===== NEW DIAGNOSTIC REPORT =====")
    print(report)
    print("=================================")

    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(debug=False)