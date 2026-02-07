# app.py
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS  # <--- 1. IMPORT ADDED HERE
import time
import random

app = Flask(__name__)
CORS(app)  # <--- 2. SETUP ADDED HERE (Allows your HTML to talk to this Python script)

# --- THE "AI" LOGIC ---
# In a real app, you would load a TensorFlow/PyTorch model here.
# For the project demo, we simulate the AI's response.

DISEASES = [
    {
        "name": "Red Rot (Sugarcane)",
        "confidence": "96.2%",
        "treatment": [
            "Use disease-free seed setts.",
            "Remove and burn affected clumps.",
            "Practice crop rotation with rice or green manure."
        ]
    },
    {
        "name": "Whip Smut (Sugarcane)",
        "confidence": "88.5%",
        "treatment": [
            "Treat setts with hot water (50°C for 2 hours).",
            "Apply fungicides like Triadimefon.",
            "Use resistant varieties."
        ]
    },
    {
        "name": "Healthy Sugarcane",
        "confidence": "99.1%",
        "treatment": [
            "No treatment needed.",
            "Maintain proper irrigation.",
            "Add nitrogen-based fertilizer as scheduled."
        ]
    }
]

# --- ROUTES ---

@app.route('/')
def home():
    # This serves your HTML file. Make sure index.html is in a folder named 'templates'
    return render_template('index.html') 

@app.route('/predict', methods=['POST'])
def predict():
    # 1. Check if image was uploaded
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    
    # 2. Simulate AI Processing Time (makes it look real)
    time.sleep(2) 
    
    # 3. "Analyze" the image (Randomly pick a result for the demo)
    # In a real project, you would pass 'file' to your ML model here.
    result = random.choice(DISEASES)
    
    return jsonify(result)

if __name__ == '__main__':
    print("AgriSmart AI Server is Running on http://127.0.0.1:5000")
    app.run(debug=True)