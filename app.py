# app.py
from flask import Flask, request, jsonify
import logging

app = Flask(__name__)

# Simple mock model predictions and baseline
models = {
    "baseline": lambda x: 0.5,
    "model_a": lambda x: 0.7,
    "model_b": lambda x: 0.8,
}

@app.route('/predict', methods=['GET'])
def predict():
    country = request.args.get('country')
    logging.info(f"Prediction request received for country: {country}")

    if country == "all":
        # Aggregate predictions for all countries (mock)
        prediction = sum(model(None) for model in models.values()) / len(models)
    elif country:
        # Predict for specific country (mock)
        prediction = models.get("model_a", lambda x: 0)(country)
    else:
        return jsonify({"error": "Country parameter is required"}), 400

    return jsonify({"country": country, "prediction": prediction})

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    app.run(host='0.0.0.0', port=5000)
