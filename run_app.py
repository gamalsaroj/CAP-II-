#!/usr/bin/env python3
"""
Startup script for Nepali Character Recognition Web App
"""

import os
import sys
import subprocess

def check_requirements():
    """Check if all required files exist"""
    required_files = [
        'best_model.h5',
        'class_mapping.json',
        'app.py',
        'templates/index.html',
        'static/style.css',
        'static/script.js'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    
    return True

def main():
    print("🚀 Nepali Character Recognition Web App")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('app.py'):
        print("❌ Please run this script from the cap2 directory")
        sys.exit(1)
    
    # Check requirements
    if not check_requirements():
        print("\n💡 Make sure you have:")
        print("   1. Trained model (best_model.h5)")
        print("   2. Class mapping (class_mapping.json)")
        print("   3. All web files (templates/, static/)")
        print("\nRun 'python model_train.py' first if you don't have a trained model.")
        sys.exit(1)
    
    print("✅ All required files found!")
    print("\n🌐 Starting web server...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    # Run the Flask app
    try:
        # Use the virtual environment Python
        python_path = os.path.join('venv', 'Scripts', 'python.exe')
        if os.path.exists(python_path):
            subprocess.run([python_path, 'app.py'], check=True)
        else:
            subprocess.run([sys.executable, 'app.py'], check=True)
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped. Goodbye!")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error running the app: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()