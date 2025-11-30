# Nepali Character Recognition Web App

A modern web application for recognizing Nepali characters and digits using deep learning.

## 🌟 Features

- **Upload Images**: Drag and drop or browse to upload character images
- **Draw Characters**: Interactive canvas for drawing characters directly
- **Real-time Prediction**: AI-powered character recognition with confidence scores
- **Top 5 Predictions**: See the most likely character predictions
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Modern UI**: Beautiful, intuitive interface with animations

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Virtual environment activated
- Trained model (`best_model.h5`)
- Class mapping (`class_mapping.json`)

### Installation
```bash
# Install required packages
pip install flask flask-cors pillow

# Run the application
python run_app.py
```

### Access the App
Open your browser and go to: **http://localhost:5000**

## 📁 Project Structure

```
cap2/
├── app.py                 # Flask backend API
├── run_app.py            # Startup script
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── style.css         # CSS styles
│   └── script.js         # JavaScript functionality
├── best_model.h5         # Trained TensorFlow model
├── class_mapping.json    # Character class mappings
└── WEB_APP_README.md     # This file
```

## 🔧 API Endpoints

### `GET /`
Serves the main web application

### `POST /api/predict`
Predicts character from uploaded image
```json
{
  "image": "data:image/png;base64,..."
}
```

**Response:**
```json
{
  "success": true,
  "prediction": {
    "character": "अ",
    "confidence": 0.95,
    "top_5": [
      {"character": "अ", "confidence": 0.95},
      {"character": "आ", "confidence": 0.03},
      ...
    ]
  }
}
```

### `GET /api/status`
Returns server and model status
```json
{
  "status": "running",
  "model_loaded": true,
  "mapping_loaded": true,
  "num_classes": 58
}
```

### `GET /api/classes`
Returns all available character classes
```json
{
  "success": true,
  "classes": ["अ", "आ", "इ", ...],
  "num_classes": 58
}
```

## 🎨 How to Use

### Method 1: Upload Image
1. Click "Choose File" or drag and drop an image
2. The system will automatically predict the character
3. View results with confidence scores

### Method 2: Draw Character
1. Use the drawing canvas to draw a character
2. Click "Predict" to analyze your drawing
3. Use "Clear" to start over

### Keyboard Shortcuts
- **Ctrl+Enter**: Predict current drawing
- **Ctrl+Backspace**: Clear canvas

## 🔧 Customization

### Styling
Edit `static/style.css` to customize the appearance:
- Colors and gradients
- Layout and spacing
- Animations and effects

### Functionality
Edit `static/script.js` to add features:
- Drawing tools (brush size, colors)
- Image preprocessing options
- Additional prediction displays

### Backend
Edit `app.py` to modify:
- API endpoints
- Image processing
- Model inference

## 📱 Mobile Support

The app is fully responsive and includes:
- Touch drawing support
- Mobile-optimized interface
- Gesture-friendly controls

## 🐛 Troubleshooting

### Model Not Loading
- Ensure `best_model.h5` exists in the project directory
- Check that the model was trained with compatible TensorFlow version
- Verify `class_mapping.json` is present and valid

### Server Won't Start
- Check that Flask is installed: `pip install flask`
- Ensure port 5000 is not in use
- Verify all template and static files exist

### Predictions Not Working
- Check browser console for JavaScript errors
- Verify API endpoints are responding
- Ensure images are being processed correctly

### Canvas Drawing Issues
- Clear browser cache
- Check that JavaScript is enabled
- Try different browsers

## 🚀 Deployment

### Local Network Access
Change the Flask app host:
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

### Production Deployment
For production, consider:
- Using Gunicorn or uWSGI
- Setting up nginx reverse proxy
- Enabling HTTPS
- Adding rate limiting

## 📊 Performance

- **Model Size**: ~6MB (compressed)
- **Prediction Time**: ~100-200ms
- **Supported Formats**: PNG, JPG, JPEG
- **Max Image Size**: 10MB (configurable)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- TensorFlow team for the ML framework
- Flask team for the web framework
- Font Awesome for icons
- Google Fonts for typography