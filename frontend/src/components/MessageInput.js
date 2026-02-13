import React, { useState, useRef, useEffect } from 'react';
import { predictMessage } from '../services/api';

const MessageInput = ({ onMessageSent, onPredictionReceived }) => {
  const [message, setMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [previewMessage, setPreviewMessage] = useState(null);
  const previewTimerRef = useRef(null);

  // Cleanup timer on unmount
  useEffect(() => {
    return () => {
      if (previewTimerRef.current) {
        clearTimeout(previewTimerRef.current);
      }
    };
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    // Validate message
    if (!message.trim()) {
      setError('Please enter a message');
      return;
    }

    setLoading(true);
    setError('');

    // Clear any existing preview timer
    if (previewTimerRef.current) {
      clearTimeout(previewTimerRef.current);
    }

    try {
      // Call API to predict
      const result = await predictMessage(message);
      
      // Show toast notification with prediction result
      if (onPredictionReceived) {
        onPredictionReceived({
          prediction: result.prediction,
          messageText: message
        });
      }
      
      // Create preview message (temporary display for 10 seconds)
      const preview = {
        text: message,
        prediction: result.prediction,
        timestamp: new Date().toISOString()
      };
      
      setPreviewMessage(preview);
      
      // Set timer to clear preview after 10 seconds
      previewTimerRef.current = setTimeout(() => {
        setPreviewMessage(null);
      }, 10000);
      
      // Notify parent component to refresh messages list
      // This adds the message permanently to Inbox/Spam
      if (onMessageSent) {
        onMessageSent();
      }
      
      // Clear input after successful submission
      setTimeout(() => {
        setMessage('');
      }, 500);
      
    } catch (err) {
      setError(err.error || 'Failed to classify message. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  /**
   * Close preview manually
   */
  const closePreview = () => {
    if (previewTimerRef.current) {
      clearTimeout(previewTimerRef.current);
    }
    setPreviewMessage(null);
  };

  /**
   * Format timestamp for preview
   */
  const formatTime = (timestamp) => {
    const date = new Date(timestamp);
    return date.toLocaleTimeString('en-US', { 
      hour: '2-digit', 
      minute: '2-digit',
      second: '2-digit'
    });
  };

  return (
    <div className="message-input-container">
      <div className="input-header">
        <h2>Test Message</h2>
        <p className="input-subtitle">Enter a message to classify</p>
      </div>

      <form onSubmit={handleSubmit} className="message-form">
        <textarea
          className="message-textarea"
          placeholder="Type or paste your message here..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          disabled={loading}
          rows={6}
        />

        <button 
          type="submit" 
          className="submit-button"
          disabled={loading || !message.trim()}
        >
          {loading ? (
            <>
              <span className="spinner"></span>
              Analyzing...
            </>
          ) : (
            <>
              <span className="button-icon">🔍</span>
              Classify Message
            </>
          )}
        </button>
      </form>

      {/* Error Message */}
      {error && (
        <div className="error-message">
          <span className="error-icon">⚠️</span>
          {error}
        </div>
      )}

      {/* Preview Card - Shows for 10 seconds */}
      {previewMessage && (
        <div className={`preview-card ${previewMessage.prediction}`}>
          <div className="preview-header">
            <div className="preview-header-left">
              <span className={`preview-badge ${previewMessage.prediction}`}>
                {previewMessage.prediction === 'spam' ? '🚫 SPAM' : '✅ HAM'}
              </span>
              <span className="preview-timer">
                ⏱️ Preview (10s)
              </span>
            </div>
            <button 
              className="preview-close"
              onClick={closePreview}
              title="Close preview"
            >
              ✕
            </button>
          </div>
          
          <div className="preview-content">
            <p className="preview-label">Your Message:</p>
            <div className="preview-text">
              {previewMessage.text}
            </div>
          </div>
          
          <div className="preview-footer">
            <span className="preview-time">
              Sent at {formatTime(previewMessage.timestamp)}
            </span>
            <span className={`preview-status ${previewMessage.prediction}`}>
              {previewMessage.prediction === 'spam' 
                ? 'Added to Spam folder' 
                : 'Added to Inbox'}
            </span>
          </div>
        </div>
      )}

      {/* Info Box */}
      <div className="info-box">
        <p className="info-text">
          💡 Messages are permanently saved to {' '}
          {previewMessage 
            ? `${previewMessage.prediction === 'spam' ? 'Spam' : 'Inbox'} folder`
            : 'Inbox or Spam based on classification'}
        </p>
      </div>
    </div>
  );
};

export default MessageInput;