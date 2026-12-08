
from flask import Flask, jsonify, request
from flask_cors import CORS

from irrigation import get_irrigation_advice
from weather import get_weather

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "project": "KrishiJal",
        "status": "Backend is running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "OK"
    })


@app.route("/api/weather", methods=["GET"])
def weather():
    result = get_weather()

    if "error" in result:
        return jsonify(result), 503

    return jsonify(result)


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
