from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from mistral_model import model
import traceback
from flask import send_file
from image_model import generate_image
import os


app = Flask(__name__)
CORS(app)
import glob

def clear_static_folder():
    for file in glob.glob("static/day*.png"):
        os.remove(file)

clear_static_folder()

@app.route('/',methods=['POST'])
def home():
    if not request.get_json():
        return jsonify({"Error": "Request must be Json"}) , 400
    data =request.get_json()
    days =data.get('days',"").strip()
    budget=data.get('budget',"").strip()
    dest =data.get('dest',"").strip()

    if not days or not budget or not dest :
        return jsonify({"error":"days parameter is required"})
    prompt = (
        f"Generate a detailed {days}-day travel itinerary for {dest} within a budget of ₹{budget}. "
        "Include offbeat locations, local food suggestions, and a short description for each day."
    )

    try:
        itinerary =model(prompt)
        return jsonify({'itinerary':itinerary})
    except Exception as e:
        traceback.print_exc() 
        return jsonify({'error':str(e)}), 500
    
@app.route('/generate-image', methods=['POST'])
def generate_image_endpoint():
    data = request.get_json()
    prompt = data.get("prompt", "")
    print(f"🔍 Prompt received (length {len(prompt)}): {prompt[:100]}...")  # Log first 100 chars

    image_path = generate_image(prompt)

    if image_path and os.path.exists(image_path):
        return send_file(image_path, mimetype='image/png')
    else:
        return jsonify({"error": "Image generation failed"}), 500


    


if __name__ == "__main__":
    app.run(debug=False)

