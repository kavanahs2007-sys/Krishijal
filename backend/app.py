
from flask import Flask, jsonify, request
from flask_cors import CORS

from irrigation import get_irrigation_advice
from weather import get_weather
from farmer import validate_farmer
from database import (
    initialize_database,
    save_recommendation,
    get_recommendation_history
)

app = Flask(__name__)
CORS(app)

initialize_database()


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


@app.route("/api/recommendation", methods=["POST"])
def recommendation():
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Farmer details required"
            }), 400

        is_valid, farmer_data = validate_farmer(data)

        if not is_valid:
            return jsonify({
                "error": farmer_data
            }), 400

        weather_data = get_weather()

        if "error" in weather_data:
            return jsonify(weather_data), 503

        temperature = float(weather_data["temperature"])
        rainfall = float(weather_data["forecast_rainfall"])

        advice = get_irrigation_advice(
            farmer_data["crop"],
            farmer_data["soil"],
            temperature,
            rainfall
        )

        save_recommendation(
            farmer_data,
            weather_data,
            advice
        )

        return jsonify({
            "farmer": farmer_data,
            "weather": weather_data,
            "irrigation_advice": advice
        })

    except (TypeError, ValueError):
        return jsonify({
            "error": "Invalid input values"
        }), 400


@app.route("/api/history", methods=["GET"])
def history():
    records = get_recommendation_history()

    return jsonify({
        "total_records": len(records),
        "history": records
    })


if __name__ == "__main__":
    app.run(debug=True)
