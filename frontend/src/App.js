import React, { useState, useEffect } from 'react';
import Sidebar from './components/Sidebar';
import MessageList from './components/MessageList';
import MessageInput from './components/MessageInput';
import Toast from './components/Toast';
import { getAllMessages } from './services/api';
import './styles.css';

function App() {
  const [messages, setMessages] = useState([]);
  const [activeTab, setActiveTab] = useState('inbox');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [toast, setToast] = useState(null);

  // Load messages on component mount
  useEffect(() => {
    fetchMessages();
  }, []);

  /**
   * Fetch all messages from backend
   * All messages are permanent
   */
  const fetchMessages = async () => {
    try {
      setLoading(true);
      setError('');
      const data = await getAllMessages();
      setMessages(data.messages || []);
    } catch (err) {
      setError('Failed to load messages. Please check if the server is running.');
      console.error('Error fetching messages:', err);
    } finally {
      setLoading(false);
    }
  };

  /**
   * Handle new message sent
   * Refresh messages to include the new permanent message
   */
  const handleMessageSent = () => {
    setTimeout(() => {
      fetchMessages();
    }, 500);
  };

  /**
   * Handle prediction received - show toast notification
   * This is ONLY for new messages, not for user feedback
   */
  const handlePredictionReceived = (prediction) => {
    const toastMessage = prediction.prediction === 'spam' 
      ? 'Message classified as SPAM' 
      : 'Message classified as HAM';
    
    setToast({
      message: toastMessage,
      type: prediction.prediction
    });
  };

  /**
   * Close toast notification
   */
  const closeToast = () => {
    setToast(null);
  };

  /**
   * Handle feedback submission with immediate state update
   * NO toast notification for user feedback - silent update
   */
  const handleFeedbackSubmitted = (response) => {
    if (response.success && response.message) {
      // Update the specific message in state immediately
      setMessages(prevMessages =>
        prevMessages.map(msg =>
          msg.id === response.message.id 
            ? {
                ...msg,
                user_label: response.message.user_label,
                is_correct: response.message.is_correct,
                feedback_time: response.message.feedback_time
              }
            : msg
        )
      );
    }
  };

  /**
   * Calculate message counts based on final label
   */
  const getFinalLabel = (message) => {
    return message.user_label ? message.user_label : message.prediction;
  };

  const hamCount = messages.filter(msg => getFinalLabel(msg) === 'ham').length;
  const spamCount = messages.filter(msg => getFinalLabel(msg) === 'spam').length;

  return (
    <div className="app">
      {/* Toast Notification - Top Right */}
      {toast && (
        <Toast 
          message={toast.message}
          type={toast.type}
          onClose={closeToast}
        />
      )}

      {/* Left Side - Navigation and Message List */}
      <div className="left-panel">
        <Sidebar 
          activeTab={activeTab}
          setActiveTab={setActiveTab}
          hamCount={hamCount}
          spamCount={spamCount}
        />
        
        <div className="content-area">
          {loading ? (
            <div className="loading-container">
              <div className="loading-spinner"></div>
              <p className="loading-text">Loading messages...</p>
            </div>
          ) : error ? (
            <div className="error-container">
              <div className="error-icon-large">⚠️</div>
              <p className="error-text-large">{error}</p>
              <button 
                className="retry-button"
                onClick={fetchMessages}
              >
                Retry
              </button>
            </div>
          ) : (
            <MessageList 
              messages={messages}
              activeTab={activeTab}
              onFeedbackSubmitted={handleFeedbackSubmitted}
            />
          )}
        </div>
      </div>

      {/* Right Side - Message Input */}
      <div className="right-panel">
        <MessageInput 
          onMessageSent={handleMessageSent}
          onPredictionReceived={handlePredictionReceived}
        />
      </div>
    </div>
  );
}

export default App;