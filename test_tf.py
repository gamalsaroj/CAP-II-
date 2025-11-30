#!/usr/bin/env python3
"""Simple TensorFlow test script"""

print("Testing TensorFlow installation...")

try:
    import tensorflow as tf
    print(f"✅ TensorFlow version: {tf.__version__}")
    
    # Test basic operations
    print("Testing basic operations...")
    a = tf.constant([1, 2, 3])
    b = tf.constant([4, 5, 6])
    c = tf.add(a, b)
    print(f"✅ Basic math works: {c.numpy()}")
    
    # Test Keras
    from tensorflow import keras
    print("✅ Keras import successful")
    
    # Test GPU
    gpus = tf.config.list_physical_devices('GPU')
    if gpus:
        print(f"✅ Found {len(gpus)} GPU(s): {[gpu.name for gpu in gpus]}")
    else:
        print("ℹ️  No GPU found, using CPU")
    
    print("🎉 TensorFlow is working correctly!")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
except Exception as e:
    print(f"❌ Error: {e}")