
import os

from flask import Flask, jsonify, request, send_file
from flask_cors import CORS

from mistral_model import generate_itinerary

app = Flask(__name__)

CORS(
    app,
    resources={
        r"/*": {
            "origins": ["http://localhost:3000"]
        }
    }
)


@app.route("/", methods=["GET"])
def health():
    return jsonify({
        "status": "running",
        "message": "AI Buddy Travel backend is ready"
    }), 200


@app.route("/", methods=["POST"])
def create_itinerary():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must be valid JSON."
        }), 400

    destination = str(data.get("dest", "")).strip()

    try:
        days = int(data.get("days"))
        budget = float(data.get("budget"))
    except (TypeError, ValueError):
        return jsonify({
            "error": "Days and budget must be valid numbers."
        }), 400

    if not destination:
        return jsonify({
            "error": "Destination is required."
        }), 400

    if days < 1 or days > 14:
        return jsonify({
            "error": "Days must be between 1 and 14."
        }), 400

    if budget <= 0:
        return jsonify({
            "error": "Budget must be greater than zero."
        }), 400

    try:
        itinerary = generate_itinerary(
            destination=destination,
            days=days,
            budget=budget
        )

        return jsonify({
            "success": True,
            "itinerary": itinerary
        }), 200

    except RuntimeError as exc:
        app.logger.exception("Itinerary generation failed")

        return jsonify({
            "error": str(exc)
        }), 502

    except Exception:
        app.logger.exception("Unexpected itinerary error")

        return jsonify({
            "error": "Something went wrong while generating the itinerary."
        }), 500


@app.route("/generate-image", methods=["POST"])
def generate_image_endpoint():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Request body must be valid JSON."
        }), 400

    prompt = data.get("prompt", "")

    if not isinstance(prompt, str) or not prompt.strip():
        return jsonify({
            "error": "Image prompt is required."
        }), 400

    try:
        from image_model import generate_image

        image_path = generate_image(prompt.strip())

        if not image_path or not os.path.isfile(image_path):
            raise RuntimeError("Image file was not created.")

        return send_file(
            image_path,
            mimetype="image/jpeg",
            as_attachment=False
        )

    except RuntimeError as exc:
        app.logger.exception("Image generation failed")

        return jsonify({
            "error": str(exc)
        }), 502

    except Exception:
        app.logger.exception("Unexpected image generation error")

        return jsonify({
            "error": "Image generation failed. Check backend logs."
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
