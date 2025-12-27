"""Flask API for FakeNewsDetector.

Provides a `/predict` POST endpoint which accepts JSON `{ "text": "..." }`
and returns JSON:

  { "prediction": "Fake" | "Real", "confidence": float }

This implementation uses `model.predict.predict` so you can replace the
predictor implementation later with a real ML model (DistilBERT) without
changing the API contract.
"""
from flask import Flask, request, jsonify
import logging
import os
import sys
from pathlib import Path

# Ensure the project root (parent of this api folder) is on sys.path so
# `from model.predict import predict` works regardless of current working dir.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
	sys.path.insert(0, str(ROOT))

# Try to import the local predictor. Keep imports simple and local so the
# API is easy to run during development.
from model.predict import predict as model_predict

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)


@app.route("/predict", methods=["POST"])
def predict():
	"""Receive text and return prediction JSON.

	Expected input: JSON {"text": "..."}
	Returns: {"prediction": "Fake"|"Real", "confidence": float}
	"""
	try:
		data = request.get_json(force=True)
	except Exception as e:
		app.logger.exception("Invalid JSON")
		return jsonify({"error": "Invalid JSON payload"}), 400

	if not data or "text" not in data:
		return jsonify({"error": "Missing 'text' in request body"}), 400

	text = data.get("text", "")

	# Call the model/predictor (this is synchronous and simple)
	try:
		result = model_predict(text)
	except Exception as e:
		app.logger.exception("Prediction failed")
		return jsonify({"error": f"Prediction failed: {str(e)}"}), 500

	# Ensure the response follows the expected schema
	if not isinstance(result, dict) or "prediction" not in result or "confidence" not in result:
		return jsonify({"error": "Model returned unexpected response format"}), 500

	return jsonify(result), 200


if __name__ == "__main__":
	# Run the Flask app on localhost:5000 (the Streamlit frontend expects this URL by default)
	app.run(host="127.0.0.1", port=5000, debug=True)

