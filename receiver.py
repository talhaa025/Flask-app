import json, os
from datetime import datetime
from flask import Flask, request, jsonify

app = Flask(__name__)
OUT = "received_reports"
os.makedirs(OUT, exist_ok=True)

@app.route("/report", methods=["POST"])
def report():
    data = request.get_json(force=True)
    name = f"report_build{data.get('build_number')}_{datetime.now().strftime('%H%M%S')}.json"
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(data, f, indent=2)
    print(f"\n=== REPORT RECEIVED: {name} ===")
    print(json.dumps(data, indent=2))
    return jsonify({"status": "received", "file": name}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
