import mysql.connector
from mysql.connector import Error
import os
from contextlib import contextmanager
from datetime import datetime

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'sms_spam_db'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'root'),
    'port': os.getenv('DB_PORT', '3306')
}

@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = None
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        yield conn
        conn.commit()
    except Exception as e:
        if conn:
            conn.rollback()
        raise e
    finally:
        if conn and conn.is_connected():
            conn.close()

def init_db():
    """Initialize database and create tables if they don't exist"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            
            # Create messages table with user feedback columns
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    message_text TEXT NOT NULL,
                    prediction VARCHAR(10) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    user_label VARCHAR(10) DEFAULT NULL,
                    is_correct BOOLEAN DEFAULT NULL,
                    feedback_time TIMESTAMP NULL DEFAULT NULL,
                    INDEX idx_created_at (created_at DESC),
                    INDEX idx_prediction (prediction),
                    INDEX idx_user_label (user_label),
                    INDEX idx_is_correct (is_correct),
                    INDEX idx_feedback_time (feedback_time DESC)
                )
            """)
            
            cursor.close()
            print("✓ Database initialized successfully")
            return True
    except Exception as e:
        print(f"✗ Database initialization error: {str(e)}")
        return False

def save_message(message_text, prediction):
    """Save a message and its prediction to the database"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO messages (message_text, prediction) VALUES (%s, %s)",
                (message_text, prediction)
            )
            message_id = cursor.lastrowid
            cursor.close()
            return message_id
    except Exception as e:
        print(f"Error saving message: {str(e)}")
        raise e

def get_all_messages():
    """Retrieve all messages from the database, sorted by newest first"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT id, message_text, prediction, created_at,
                       user_label, is_correct, feedback_time
                FROM messages 
                ORDER BY created_at DESC
            """)
            messages = cursor.fetchall()
            cursor.close()
            return messages
    except Exception as e:
        print(f"Error retrieving messages: {str(e)}")
        raise e

def update_user_feedback(message_id, user_label):
    """
    Update user feedback for a specific message
    
    Args:
        message_id (int): ID of the message to update
        user_label (str): User's classification ('spam' or 'ham')
    
    Returns:
        dict: Updated message data
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            # First, get the current message to check model prediction
            cursor.execute(
                "SELECT id, message_text, prediction, created_at FROM messages WHERE id = %s",
                (message_id,)
            )
            message = cursor.fetchone()
            
            if not message:
                cursor.close()
                return None
            
            # Determine if model prediction was correct
            model_prediction = message['prediction']
            is_correct = (model_prediction == user_label)
            
            # Update the message with user feedback
            cursor.execute("""
                UPDATE messages 
                SET user_label = %s,
                    is_correct = %s,
                    feedback_time = %s
                WHERE id = %s
            """, (user_label, is_correct, datetime.utcnow(), message_id))
            
            # Fetch the updated message
            cursor.execute("""
                SELECT id, message_text, prediction, created_at,
                       user_label, is_correct, feedback_time
                FROM messages 
                WHERE id = %s
            """, (message_id,))
            
            updated_message = cursor.fetchone()
            cursor.close()
            
            return updated_message
            
    except Exception as e:
        print(f"Error updating user feedback: {str(e)}")
        raise e

def get_feedback_statistics():
    """
    Get statistics about user feedback
    
    Returns:
        dict: Statistics about feedback accuracy
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            
            # Total messages with feedback
            cursor.execute("""
                SELECT COUNT(*) as total_feedback
                FROM messages 
                WHERE user_label IS NOT NULL
            """)
            total_feedback = cursor.fetchone()['total_feedback']
            
            # Correct predictions
            cursor.execute("""
                SELECT COUNT(*) as correct_predictions
                FROM messages 
                WHERE is_correct = TRUE
            """)
            correct_predictions = cursor.fetchone()['correct_predictions']
            
            # Incorrect predictions
            cursor.execute("""
                SELECT COUNT(*) as incorrect_predictions
                FROM messages 
                WHERE is_correct = FALSE
            """)
            incorrect_predictions = cursor.fetchone()['incorrect_predictions']
            
            # Model accuracy
            accuracy = 0
            if total_feedback > 0:
                accuracy = round((correct_predictions / total_feedback) * 100, 2)
            
            # Breakdown by prediction type
            cursor.execute("""
                SELECT 
                    prediction as model_prediction,
                    user_label,
                    COUNT(*) as count
                FROM messages
                WHERE user_label IS NOT NULL
                GROUP BY prediction, user_label
            """)
            breakdown = cursor.fetchall()
            
            cursor.close()
            
            return {
                'total_feedback': total_feedback,
                'correct_predictions': correct_predictions,
                'incorrect_predictions': incorrect_predictions,
                'accuracy': accuracy,
                'breakdown': breakdown
            }
            
    except Exception as e:
        print(f"Error getting feedback statistics: {str(e)}")
        raise e

def get_messages_for_retraining():
    """
    Get all messages with user feedback for model retraining
    
    Returns:
        list: Messages with user corrections
    """
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("""
                SELECT id, message_text, prediction, user_label, is_correct, feedback_time
                FROM messages
                WHERE user_label IS NOT NULL
                ORDER BY feedback_time DESC
            """)
            messages = cursor.fetchall()
            cursor.close()
            return messages
    except Exception as e:
        print(f"Error getting messages for retraining: {str(e)}")
        raise e

def test_connection():
    """Test database connection"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            cursor.close()
            return True
    except Exception as e:
        print(f"Database connection test failed: {str(e)}")
        return False