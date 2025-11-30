#!/usr/bin/env python3
"""
Example training script using the fixed notebook code
This demonstrates how to train one of the models
"""

# Import the fixed notebook code
from notebook_fixed import *

if __name__ == "__main__":
    print("\n🎯 Training Example - Simple CNN Model")
    print("="*50)
    
    # Train the Simple CNN model (fastest to train)
    print("Training Simple CNN for 5 epochs (quick demo)...")
    
    # Reduce epochs for quick demo
    demo_epochs = 5
    
    history_3 = train_model(
        model_3, 
        "Simple CNN Demo", 
        train_generator_300, 
        validation_generator_300, 
        epochs=demo_epochs
    )
    
    plot_history(history_3, "Simple CNN Demo")
    
    print("\n✅ Demo training complete!")
    print("Check the './visuals/' directory for model plots and training history.")
    print("\nTo train other models, edit notebook_fixed.py and uncomment the desired training sections.")