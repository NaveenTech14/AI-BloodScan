from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({"status": "AI BloodScan backend running"})

@app.route("/predict", methods=["POST"])
def predict():
    return jsonify({
        "prediction": "Test response",
        "confidence": "0.99"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
