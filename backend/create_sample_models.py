#!/usr/bin/env python3
"""
Script to create sample/dummy model files for testing purposes.
Replace these with your actual trained models.

This script creates basic models that can classify messages, but they won't be accurate.
For production use, train proper models on a spam dataset.
"""

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import os

# Sample training data (minimal for demonstration)
sample_messages = [
    "Hello, how are you?",
    "Can we meet tomorrow?",
    "Free money! Click here now!",
    "Congratulations! You've won $1000!",
    "What time is the meeting?",
    "URGENT! Claim your prize now!",
    "Thanks for your help",
    "Get rich quick! Limited time offer!",
    "See you later",
    "Win a free iPhone! Act fast!"
]

sample_labels = [
    0,  # ham
    0,  # ham
    1,  # spam
    1,  # spam
    0,  # ham
    1,  # spam
    0,  # ham
    1,  # spam
    0,  # ham
    1   # spam
]

def create_sample_models():
    """Create sample model and vectorizer files"""
    
    print("Creating sample ML models...")
    print("⚠️  WARNING: These are dummy models for testing only!")
    print("⚠️  For production, train models on a proper spam dataset.\n")
    
    # Create model directory if it doesn't exist
    model_dir = os.path.join(os.path.dirname(__file__), 'model')
    os.makedirs(model_dir, exist_ok=True)
    
    # Create TF-IDF vectorizer
    print("1. Creating TF-IDF Vectorizer...")
    vectorizer = TfidfVectorizer(
        max_features=500,
        min_df=1,
        max_df=0.8,
        lowercase=True,
        stop_words='english'
    )
    
    # Fit vectorizer on sample messages
    X_train = vectorizer.fit_transform(sample_messages)
    
    # Save vectorizer
    vectorizer_path = os.path.join(model_dir, 'tfidf_vectorizer.pkl')
    joblib.dump(vectorizer, vectorizer_path)
    print(f"   ✓ Saved: {vectorizer_path}")
    
    # Create and train a simple Naive Bayes classifier
    print("\n2. Creating Spam Classification Model...")
    classifier = MultinomialNB(alpha=0.1)
    classifier.fit(X_train, sample_labels)
    
    # Save model
    model_path = os.path.join(model_dir, 'spam_model.pkl')
    joblib.dump(classifier, model_path)
    print(f"   ✓ Saved: {model_path}")
    
    # Test the models
    print("\n3. Testing models...")
    test_messages = [
        "Hello friend, how are you?",
        "WIN FREE MONEY NOW!!!"
    ]
    
    for msg in test_messages:
        vectorized = vectorizer.transform([msg])
        prediction = classifier.predict(vectorized)[0]
        label = "SPAM" if prediction == 1 else "HAM"
        print(f"   Message: '{msg}'")
        print(f"   Prediction: {label}\n")
    
    print("✅ Sample models created successfully!")
    print("\nNext steps:")
    print("1. Start the backend: python app.py")
    print("2. Start the frontend: cd ../frontend && npm start")
    print("\n⚠️  Remember to replace these with properly trained models for production!")

if __name__ == "__main__":
    try:
        create_sample_models()
    except Exception as e:
        print(f"\n❌ Error creating models: {str(e)}")
        print("Make sure you have scikit-learn installed: pip install scikit-learn")
