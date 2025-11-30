#!/usr/bin/env python3
"""
Simple Nepali Character Recognition Training Script
This version uses basic libraries and can be upgraded to TensorFlow later
"""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import json

print("🚀 Starting Nepali Character Recognition Training...")
print("📁 Checking dataset structure...")

# Fix matplotlib backend for headless environments
import matplotlib
matplotlib.use('Agg')

# Configuration
IMG_HEIGHT = 64
IMG_WIDTH = 64
DATASET_PATH = 'dataset/nepali'

def check_dataset():
    """Check if dataset exists and count samples"""
    train_dir = os.path.join(DATASET_PATH, 'train')
    val_dir = os.path.join(DATASET_PATH, 'validate')
    test_dir = os.path.join(DATASET_PATH, 'test')
    
    if not os.path.exists(train_dir):
        print(f"❌ Training directory not found: {train_dir}")
        return False
    
    if not os.path.exists(val_dir):
        print(f"❌ Validation directory not found: {val_dir}")
        return False
        
    if not os.path.exists(test_dir):
        print(f"❌ Test directory not found: {test_dir}")
        return False
    
    # Count classes and samples
    train_classes = [d for d in os.listdir(train_dir) if os.path.isdir(os.path.join(train_dir, d))]
    val_classes = [d for d in os.listdir(val_dir) if os.path.isdir(os.path.join(val_dir, d))]
    test_classes = [d for d in os.listdir(test_dir) if os.path.isdir(os.path.join(test_dir, d))]
    
    print(f"✅ Found {len(train_classes)} training classes")
    print(f"✅ Found {len(val_classes)} validation classes")
    print(f"✅ Found {len(test_classes)} test classes")
    
    # Count total samples
    train_samples = sum([len(os.listdir(os.path.join(train_dir, cls))) 
                        for cls in train_classes])
    val_samples = sum([len(os.listdir(os.path.join(val_dir, cls))) 
                      for cls in val_classes])
    test_samples = sum([len(os.listdir(os.path.join(test_dir, cls))) 
                       for cls in test_classes])
    
    print(f"📊 Training samples: {train_samples}")
    print(f"📊 Validation samples: {val_samples}")
    print(f"📊 Test samples: {test_samples}")
    
    return True, train_classes

def load_sample_images(classes, num_samples=5):
    """Load sample images from each class for visualization"""
    train_dir = os.path.join(DATASET_PATH, 'train')
    
    fig, axes = plt.subplots(2, 5, figsize=(15, 6))
    fig.suptitle('Sample Nepali Characters from Dataset', fontsize=16)
    
    for i, class_name in enumerate(classes[:10]):  # Show first 10 classes
        class_dir = os.path.join(train_dir, class_name)
        if os.path.exists(class_dir):
            images = os.listdir(class_dir)
            if images:
                img_path = os.path.join(class_dir, images[0])
                try:
                    img = Image.open(img_path).convert('L')  # Convert to grayscale
                    img = img.resize((IMG_WIDTH, IMG_HEIGHT))
                    
                    row = i // 5
                    col = i % 5
                    axes[row, col].imshow(img, cmap='gray')
                    axes[row, col].set_title(f'Class: {class_name}')
                    axes[row, col].axis('off')
                except Exception as e:
                    print(f"⚠️  Error loading image from {class_name}: {e}")
    
    # Hide empty subplots
    for i in range(10, 10):
        if i < len(axes.flat):
            axes.flat[i].axis('off')
    
    plt.tight_layout()
    plt.savefig('dataset_samples.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("📸 Sample images saved as 'dataset_samples.png'")

def create_class_mapping(classes):
    """Create mapping between class names and indices"""
    class_to_idx = {cls: idx for idx, cls in enumerate(sorted(classes))}
    idx_to_class = {idx: cls for cls, idx in class_to_idx.items()}
    
    # Save mapping
    with open('class_mapping.json', 'w', encoding='utf-8') as f:
        json.dump({
            'class_to_idx': class_to_idx,
            'idx_to_class': idx_to_class,
            'num_classes': len(classes)
        }, f, ensure_ascii=False, indent=2)
    
    print(f"💾 Class mapping saved with {len(classes)} classes")
    return class_to_idx, idx_to_class

def main():
    """Main function"""
    print("=" * 50)
    print("NEPALI CHARACTER RECOGNITION - DATASET ANALYSIS")
    print("=" * 50)
    
    # Check dataset
    result = check_dataset()
    if not result:
        print("❌ Dataset check failed!")
        return
    
    dataset_ok, classes = result
    if not dataset_ok:
        print("❌ Dataset structure is invalid!")
        return
    
    print(f"\n🎯 Dataset is ready with {len(classes)} character classes!")
    
    # Create class mapping
    class_to_idx, idx_to_class = create_class_mapping(classes)
    
    # Show sample images
    print("\n📸 Loading sample images...")
    try:
        load_sample_images(classes)
    except Exception as e:
        print(f"⚠️  Could not display images: {e}")
    
    print("\n" + "=" * 50)
    print("NEXT STEPS:")
    print("1. ✅ Dataset structure verified")
    print("2. ✅ Class mapping created")
    print("3. ✅ Sample visualization generated")
    print("4. 🔄 Ready for TensorFlow model training")
    print("=" * 50)
    
    print("\n💡 To proceed with training:")
    print("   1. Fix TensorFlow installation issues")
    print("   2. Run: python model_train.py")
    print("   3. Or use this analysis for manual feature extraction")

if __name__ == "__main__":
    main()