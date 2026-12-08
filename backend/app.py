

from flask import Flask, jsonify, request
from irrigation import get_irrigation_advice

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "project": "KrishiJal",
        "status": "Backend is running",
        "message": "Welcome to KrishiJal API"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "OK"
    })


@app.route("/api/irrigation", methods=["POST"])
def irrigation():
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Please provide farmer details"
            }), 400

        crop = data.get("crop")
        soil = data.get("soil")
        temperature = float(data.get("temperature"))
        rainfall = float(data.get("rainfall"))

        if not crop or not soil:
            return jsonify({
                "error": "Crop and soil are required"
            }), 400

        result = get_irrigation_advice(
            crop, soil, temperature, rainfall
        )

        return jsonify(result)

    except (TypeError, ValueError):
        return jsonify({
            "error": "Temperature and rainfall must be numbers"
        }), 400


if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "project": "KrishiJal",
        "status": "Backend is running",
        "message": "Welcome to KrishiJal API"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "OK"
    })


if __name__ == "__main__":
    app.run(debug=True)
