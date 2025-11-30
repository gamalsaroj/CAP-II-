#!/usr/bin/env python3
"""
Flask Backend for Nepali Character Recognition
Provides API endpoints for character prediction
"""

import os
import io
import base64
import json
import numpy as np
from PIL import Image
import tensorflow as tf
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Global variables
model = None
class_mapping = None

def load_model_and_mapping():
    """Load the trained model and class mapping"""
    global model, class_mapping
    
    try:
        # Load the trained model
        model_path = 'best_model.h5'
        if os.path.exists(model_path):
            print(f"Loading model from {model_path}...")
            model = tf.keras.models.load_model(model_path)
            print("✅ Model loaded successfully!")
        else:
            print(f"❌ Model file not found: {model_path}")
            return False
        
        # Load class mapping
        mapping_path = 'class_mapping.json'
        if os.path.exists(mapping_path):
            with open(mapping_path, 'r', encoding='utf-8') as f:
                class_mapping = json.load(f)
            print("✅ Class mapping loaded successfully!")
        else:
            print(f"❌ Class mapping file not found: {mapping_path}")
            return False
        
        return True
    except Exception as e:
        print(f"❌ Error loading model or mapping: {e}")
        return False

def preprocess_image(image_data):
    """Preprocess image for prediction"""
    try:
        # Decode base64 image
        if image_data.startswith('data:image'):
            image_data = image_data.split(',')[1]
        
        # Convert to PIL Image
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        
        # Convert to grayscale
        image = image.convert('L')
        
        # Resize to model input size (64x64)
        image = image.resize((64, 64))
        
        # Convert to numpy array and normalize
        image_array = np.array(image) / 255.0
        
        # Reshape for model input (1, 64, 64, 1)
        image_array = image_array.reshape(1, 64, 64, 1)
        
        return image_array
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    """Predict Nepali character from uploaded image"""
    try:
        if model is None or class_mapping is None:
            return jsonify({
                'success': False,
                'error': 'Model not loaded. Please check server logs.'
            }), 500
        
        # Get image data from request
        data = request.get_json()
        if not data or 'image' not in data:
            return jsonify({
                'success': False,
                'error': 'No image data provided'
            }), 400
        
        # Preprocess image
        image_array = preprocess_image(data['image'])
        if image_array is None:
            return jsonify({
                'success': False,
                'error': 'Failed to process image'
            }), 400
        
        # Make prediction
        predictions = model.predict(image_array, verbose=0)
        predicted_class_idx = np.argmax(predictions[0])
        confidence = float(np.max(predictions[0]))
        
        # Get character name
        predicted_character = class_mapping['idx_to_class'][str(predicted_class_idx)]
        
        # Get top 5 predictions
        top_5_indices = np.argsort(predictions[0])[-5:][::-1]
        top_5_predictions = []
        
        for idx in top_5_indices:
            char = class_mapping['idx_to_class'][str(idx)]
            conf = float(predictions[0][idx])
            top_5_predictions.append({
                'character': char,
                'confidence': conf
            })
        
        return jsonify({
            'success': True,
            'prediction': {
                'character': predicted_character,
                'confidence': confidence,
                'top_5': top_5_predictions
            }
        })
        
    except Exception as e:
        print(f"Error in prediction: {e}")
        return jsonify({
            'success': False,
            'error': f'Prediction failed: {str(e)}'
        }), 500

@app.route('/api/status')
def status():
    """Check API status"""
    return jsonify({
        'status': 'running',
        'model_loaded': model is not None,
        'mapping_loaded': class_mapping is not None,
        'num_classes': len(class_mapping['class_to_idx']) if class_mapping else 0
    })

@app.route('/api/classes')
def get_classes():
    """Get all available character classes"""
    if class_mapping is None:
        return jsonify({
            'success': False,
            'error': 'Class mapping not loaded'
        }), 500
    
    return jsonify({
        'success': True,
        'classes': list(class_mapping['class_to_idx'].keys()),
        'num_classes': len(class_mapping['class_to_idx'])
    })

if __name__ == '__main__':
    print("🚀 Starting Nepali Character Recognition API...")
    
    # Load model and mapping
    if load_model_and_mapping():
        print("✅ Server ready!")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("❌ Failed to load model or mapping. Please check files and try again.")