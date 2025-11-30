import os
import sys
import numpy as np
import matplotlib.pyplot as plt

# Check if model file exists
if not os.path.exists('best_model.h5'):
    print("Error: best_model.h5 not found!")
    print("Please train the model first by running: python model_train.py")
    sys.exit(1)

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    from sklearn.metrics import classification_report, confusion_matrix
    import seaborn as sns
    print(f"TensorFlow version: {tf.__version__}")
except ImportError as e:
    print(f"Error importing required libraries: {e}")
    print("Please install required packages:")
    print("pip install tensorflow scikit-learn seaborn")
    sys.exit(1)

# Configuration
IMG_HEIGHT = 64
IMG_WIDTH = 64
BATCH_SIZE = 16  # Reduced batch size
TEST_DIR = 'dataset/nepali/test'

# Check if test directory exists
if not os.path.exists(TEST_DIR):
    print(f"Error: Test directory '{TEST_DIR}' not found!")
    print("Please make sure you're running this script from the cap2 directory")
    sys.exit(1)

def evaluate_model(model_path='best_model.h5'):
    """Evaluate the trained model on test data"""
    
    print(f"Loading model from {model_path}...")
    model = keras.models.load_model(model_path)
    
    # Create test data generator
    test_datagen = ImageDataGenerator(rescale=1./255)
    
    test_generator = test_datagen.flow_from_directory(
        TEST_DIR,
        target_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        color_mode='grayscale',
        shuffle=False  # Important for getting correct predictions
    )
    
    print(f"Test samples: {test_generator.samples}")
    print(f"Number of classes: {test_generator.num_classes}")
    
    # Evaluate model
    print("\nEvaluating model...")
    test_loss, test_accuracy = model.evaluate(test_generator, verbose=1)
    
    print(f"\nTest Results:")
    print(f"Test Loss: {test_loss:.4f}")
    print(f"Test Accuracy: {test_accuracy:.4f}")
    
    # Get predictions
    print("\nGenerating predictions...")
    predictions = model.predict(test_generator, verbose=1)
    predicted_classes = np.argmax(predictions, axis=1)
    
    # Get true labels
    true_classes = test_generator.classes
    class_labels = list(test_generator.class_indices.keys())
    
    # Classification report
    print("\nClassification Report:")
    print(classification_report(true_classes, predicted_classes, target_names=class_labels))
    
    # Confusion matrix
    cm = confusion_matrix(true_classes, predicted_classes)
    
    plt.figure(figsize=(15, 12))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=class_labels, yticklabels=class_labels)
    plt.title('Confusion Matrix')
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.xticks(rotation=45)
    plt.yticks(rotation=0)
    plt.tight_layout()
    plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return test_accuracy, predictions, true_classes

def show_sample_predictions(model_path='best_model.h5', num_samples=10):
    """Show sample predictions with images"""
    
    model = keras.models.load_model(model_path)
    
    test_datagen = ImageDataGenerator(rescale=1./255)
    test_generator = test_datagen.flow_from_directory(
        TEST_DIR,
        target_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=1,
        class_mode='categorical',
        color_mode='grayscale',
        shuffle=True
    )
    
    class_labels = list(test_generator.class_indices.keys())
    
    plt.figure(figsize=(15, 8))
    
    for i in range(num_samples):
        # Get a sample
        img, true_label = next(test_generator)
        
        # Make prediction
        prediction = model.predict(img, verbose=0)
        predicted_class = np.argmax(prediction)
        confidence = np.max(prediction)
        
        true_class = np.argmax(true_label)
        
        # Plot
        plt.subplot(2, 5, i + 1)
        plt.imshow(img[0].reshape(IMG_HEIGHT, IMG_WIDTH), cmap='gray')
        plt.title(f'True: {class_labels[true_class]}\n'
                 f'Pred: {class_labels[predicted_class]}\n'
                 f'Conf: {confidence:.2f}')
        plt.axis('off')
    
    plt.tight_layout()
    plt.savefig('sample_predictions.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    # Evaluate the model
    accuracy, predictions, true_classes = evaluate_model()
    
    # Show sample predictions
    print("\nShowing sample predictions...")
    show_sample_predictions()