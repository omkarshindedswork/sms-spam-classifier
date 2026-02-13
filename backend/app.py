from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
from datetime import datetime

# NLP Imports
import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

from database import (
    init_db, 
    save_message, 
    get_all_messages, 
    test_connection,
    update_user_feedback,
    get_feedback_statistics,
    get_messages_for_retraining
)

# Download nltk data if not already
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

app = Flask(__name__)
CORS(app)

# -------------------------------
# Preprocessing Setup
# -------------------------------
ps = PorterStemmer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    """Preprocess text for model prediction"""
    text = text.lower()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = nltk.word_tokenize(text)
    words = [ps.stem(word) for word in words if word not in stop_words]
    return " ".join(words)

# -------------------------------
# Load Model and Vectorizer
# -------------------------------
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model', 'spam_model.pkl')
VECTORIZER_PATH = os.path.join(os.path.dirname(__file__), 'model', 'tfidf_vectorizer.pkl')

try:
    spam_model = joblib.load(MODEL_PATH)
    tfidf_vectorizer = joblib.load(VECTORIZER_PATH)
    print("✓ ML model and vectorizer loaded successfully")
except Exception as e:
    print(f"✗ Error loading model: {str(e)}")
    spam_model = None
    tfidf_vectorizer = None

# -------------------------------
# Health Check
# -------------------------------
@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': spam_model is not None,
        'vectorizer_loaded': tfidf_vectorizer is not None,
        'database_connected': test_connection()
    }), 200

# -------------------------------
# Prediction Endpoint
# -------------------------------
@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict if a message is spam or ham
    
    Request body: { "message": "text here" }
    Response: { "prediction": "spam" or "ham", "message_id": id }
    """
    try:
        if not request.json or 'message' not in request.json:
            return jsonify({'error': 'Invalid request. Please provide a message.'}), 400

        message_text = request.json['message'].strip()

        if not message_text:
            return jsonify({'error': 'Message cannot be empty.'}), 400

        if spam_model is None or tfidf_vectorizer is None:
            return jsonify({'error': 'Model not loaded.'}), 500

        # Apply preprocessing
        cleaned_message = preprocess_text(message_text)

        # Vectorize
        message_vectorized = tfidf_vectorizer.transform([cleaned_message])

        # Predict
        prediction_numeric = spam_model.predict(message_vectorized)[0]
        prediction = 'spam' if prediction_numeric == 1 else 'ham'

        # Save original message to DB (only model prediction, no user label yet)
        message_id = save_message(message_text, prediction)

        return jsonify({
            'prediction': prediction,
            'message_id': message_id,
            'timestamp': datetime.utcnow().isoformat()
        }), 200

    except Exception as e:
        print(f"Prediction error: {str(e)}")
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

# -------------------------------
# Get All Messages
# -------------------------------
@app.route('/messages', methods=['GET'])
def get_messages():
    """
    Retrieve all messages from the database
    
    Response: { "messages": [...], "count": number }
    """
    try:
        messages = get_all_messages()

        # Convert datetime objects to ISO format strings
        for message in messages:
            if message.get('created_at'):
                message['created_at'] = message['created_at'].isoformat()
            if message.get('feedback_time'):
                message['feedback_time'] = message['feedback_time'].isoformat()

        return jsonify({
            'messages': messages,
            'count': len(messages)
        }), 200

    except Exception as e:
        print(f"Error retrieving messages: {str(e)}")
        return jsonify({'error': f'Failed to retrieve messages: {str(e)}'}), 500

# -------------------------------
# Statistics Endpoint
# -------------------------------
@app.route('/stats', methods=['GET'])
def get_stats():
    """Get statistics about messages"""
    try:
        messages = get_all_messages()

        spam_count = sum(1 for msg in messages if msg['prediction'] == 'spam')
        ham_count = sum(1 for msg in messages if msg['prediction'] == 'ham')

        return jsonify({
            'total': len(messages),
            'spam': spam_count,
            'ham': ham_count,
            'spam_percentage': round((spam_count / len(messages) * 100), 2) if messages else 0
        }), 200

    except Exception as e:
        print(f"Error calculating stats: {str(e)}")
        return jsonify({'error': f'Failed to calculate stats: {str(e)}'}), 500

# -------------------------------
# USER FEEDBACK ENDPOINT (NEW)
# -------------------------------
@app.route('/feedback/<int:message_id>', methods=['PUT'])
def submit_feedback(message_id):
    """
    Submit user feedback for a message
    
    Request body: { "user_label": "spam" or "ham" }
    Response: { "success": true, "message": {...} }
    """
    try:
        # Validate request body
        if not request.json or 'user_label' not in request.json:
            return jsonify({
                'error': 'Invalid request. Please provide a user_label.'
            }), 400
        
        user_label = request.json['user_label'].strip().lower()
        
        # Validate user_label value
        if user_label not in ['spam', 'ham']:
            return jsonify({
                'error': 'user_label must be either "spam" or "ham".'
            }), 400
        
        # Update database with user feedback
        updated_message = update_user_feedback(message_id, user_label)
        
        if not updated_message:
            return jsonify({
                'error': f'Message with ID {message_id} not found.'
            }), 404
        
        # Convert datetime objects to ISO format
        if updated_message.get('created_at'):
            updated_message['created_at'] = updated_message['created_at'].isoformat()
        if updated_message.get('feedback_time'):
            updated_message['feedback_time'] = updated_message['feedback_time'].isoformat()
        
        # Log feedback for monitoring
        model_prediction = updated_message['prediction']
        is_correct = updated_message['is_correct']
        status = "✓ Correct" if is_correct else "✗ Incorrect"
        
        print(f"Feedback received for message {message_id}:")
        print(f"  Model predicted: {model_prediction}")
        print(f"  User labeled: {user_label}")
        print(f"  Status: {status}")
        
        return jsonify({
            'success': True,
            'message': updated_message,
            'feedback_recorded': True,
            'model_was_correct': is_correct
        }), 200
        
    except Exception as e:
        print(f"Feedback submission error: {str(e)}")
        return jsonify({
            'error': f'Failed to submit feedback: {str(e)}'
        }), 500

# -------------------------------
# FEEDBACK STATISTICS ENDPOINT (NEW)
# -------------------------------
@app.route('/feedback/statistics', methods=['GET'])
def feedback_statistics():
    """
    Get statistics about user feedback and model accuracy
    
    Response: { "total_feedback": int, "accuracy": float, ... }
    """
    try:
        stats = get_feedback_statistics()
        
        return jsonify({
            'success': True,
            'statistics': stats
        }), 200
        
    except Exception as e:
        print(f"Error getting feedback statistics: {str(e)}")
        return jsonify({
            'error': f'Failed to get statistics: {str(e)}'
        }), 500

# -------------------------------
# RETRAINING DATA ENDPOINT (NEW)
# -------------------------------
@app.route('/retraining/data', methods=['GET'])
def get_retraining_data():
    """
    Get all messages with user feedback for model retraining
    
    This endpoint will be used for batch retraining every 15 days
    Response: { "messages": [...], "count": int }
    """
    try:
        messages = get_messages_for_retraining()
        
        # Convert datetime objects to ISO format
        for message in messages:
            if message.get('feedback_time'):
                message['feedback_time'] = message['feedback_time'].isoformat()
        
        return jsonify({
            'success': True,
            'messages': messages,
            'count': len(messages),
            'ready_for_retraining': len(messages) >= 10  # Minimum threshold
        }), 200
        
    except Exception as e:
        print(f"Error getting retraining data: {str(e)}")
        return jsonify({
            'error': f'Failed to get retraining data: {str(e)}'
        }), 500

# -------------------------------
# Error Handlers
# -------------------------------
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

# -------------------------------
# Run Server
# -------------------------------
if __name__ == '__main__':
    print("\n" + "="*50)
    print("SMS Spam Classifier API with User Feedback System")
    print("="*50)
    print("\nInitializing database...")

    if init_db():
        print("✓ Database ready")
    else:
        print("✗ Database initialization failed")
        print("Please ensure MySQL is running and configured correctly")

    print("\nStarting Flask server...")
    print("API available at: http://localhost:5000")
    print("\nNew Endpoints:")
    print("  PUT  /feedback/<message_id>  - Submit user feedback")
    print("  GET  /feedback/statistics    - Get feedback statistics")
    print("  GET  /retraining/data        - Get data for model retraining")
    print("\nPress Ctrl+C to stop\n")

    app.run(debug=True, host='0.0.0.0', port=5000)