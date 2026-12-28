from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "name": "Lion AI",
        "symbol": "XAUUSD",
        "strategy": "SNRZ PO2",
        "timeframes": ["M1", "M5", "M15", "M30", "H1", "H4", "D1"],
        "status": "WAITING"
    })

@app.route("/status")
def status():
    return jsonify({
        "message": "Lion AI is running",
        "scanner": "PO2 only"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
