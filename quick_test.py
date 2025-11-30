#!/usr/bin/env python3
"""
Quick Test Script for Nepali Character Recognition
Tests if TensorFlow and the existing model work
"""

import os
import sys

def test_tensorflow():
    """Test if TensorFlow is working"""
    try:
        import tensorflow as tf
        print(f"✅ TensorFlow {tf.__version__} imported successfully")
        
        # Test basic operations
        a = tf.constant([1, 2, 3])
        b = tf.constant([4, 5, 6])
        c = tf.add(a, b)
        print(f"✅ Basic operations work: {c.numpy()}")
        
        return True
    except ImportError as e:
        print(f"❌ TensorFlow import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ TensorFlow error: {e}")
        return False

def test_model():
    """Test if the existing model can be loaded"""
    try:
        import tensorflow as tf
        
        if not os.path.exists('best_model.h5'):
            print("❌ Model file 'best_model.h5' not found")
            return False
        
        print("🔄 Loading existing model...")
        model = tf.keras.models.load_model('best_model.h5')
        print("✅ Model loaded successfully")
        
        # Print model summary
        print("\n📋 Model Summary:")
        model.summary()
        
        return True
    except Exception as e:
        print(f"❌ Model loading failed: {e}")
        return False

def test_data_loading():
    """Test if data can be loaded"""
    try:
        from tensorflow.keras.preprocessing.image import ImageDataGenerator
        
        # Test data generator
        test_datagen = ImageDataGenerator(rescale=1./255)
        
        test_dir = 'dataset/nepali/test'
        if not os.path.exists(test_dir):
            print(f"❌ Test directory not found: {test_dir}")
            return False
        
        test_generator = test_datagen.flow_from_directory(
            test_dir,
            target_size=(64, 64),
            batch_size=1,
            class_mode='categorical',
            color_mode='grayscale'
        )
        
        print(f"✅ Data loading works - Found {test_generator.samples} test samples")
        print(f"✅ Number of classes: {test_generator.num_classes}")
        
        return True
    except Exception as e:
        print(f"❌ Data loading failed: {e}")
        return False

def run_quick_prediction():
    """Run a quick prediction test"""
    try:
        import tensorflow as tf
        from tensorflow.keras.preprocessing.image import ImageDataGenerator
        import numpy as np
        import json
        
        # Load model
        model = tf.keras.models.load_model('best_model.h5')
        
        # Load class mapping
        with open('class_mapping.json', 'r', encoding='utf-8') as f:
            mapping = json.load(f)
        idx_to_class = mapping['idx_to_class']
        
        # Create test data generator
        test_datagen = ImageDataGenerator(rescale=1./255)
        test_generator = test_datagen.flow_from_directory(
            'dataset/nepali/test',
            target_size=(64, 64),
            batch_size=1,
            class_mode='categorical',
            color_mode='grayscale',
            shuffle=True
        )
        
        # Get a sample and predict
        sample_img, sample_label = next(test_generator)
        prediction = model.predict(sample_img, verbose=0)
        predicted_class_idx = np.argmax(prediction)
        confidence = np.max(prediction)
        
        true_class_idx = np.argmax(sample_label)
        
        predicted_char = idx_to_class[str(predicted_class_idx)]
        true_char = idx_to_class[str(true_class_idx)]
        
        print(f"\n🎯 Quick Prediction Test:")
        print(f"   True character: {true_char}")
        print(f"   Predicted character: {predicted_char}")
        print(f"   Confidence: {confidence:.2f}")
        print(f"   Correct: {'✅' if predicted_class_idx == true_class_idx else '❌'}")
        
        return True
    except Exception as e:
        print(f"❌ Prediction test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🧪 Quick Test Suite for Nepali Character Recognition")
    print("=" * 60)
    
    # Test 1: TensorFlow
    print("\n1️⃣ Testing TensorFlow...")
    tf_works = test_tensorflow()
    
    if not tf_works:
        print("\n❌ TensorFlow is not working. Please run: python fix_tensorflow.py")
        return
    
    # Test 2: Model loading
    print("\n2️⃣ Testing model loading...")
    model_works = test_model()
    
    # Test 3: Data loading
    print("\n3️⃣ Testing data loading...")
    data_works = test_data_loading()
    
    # Test 4: Quick prediction
    if model_works and data_works:
        print("\n4️⃣ Testing prediction...")
        pred_works = run_quick_prediction()
    
    # Summary
    print("\n" + "=" * 60)
    print("📋 Test Results Summary:")
    print(f"   TensorFlow: {'✅' if tf_works else '❌'}")
    print(f"   Model Loading: {'✅' if model_works else '❌'}")
    print(f"   Data Loading: {'✅' if data_works else '❌'}")
    if model_works and data_works:
        print(f"   Prediction: {'✅' if pred_works else '❌'}")
    
    if all([tf_works, model_works, data_works]):
        print("\n🎉 All tests passed! Your setup is ready.")
        print("You can now run:")
        print("   - python model_train.py (to train a new model)")
        print("   - python evaluate_model.py (to evaluate existing model)")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")

if __name__ == "__main__":
    main()