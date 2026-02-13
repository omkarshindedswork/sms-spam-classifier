import React, { useState, useRef, useEffect } from 'react';
import { submitFeedback } from '../services/api';

const MessageList = ({ messages, activeTab, onFeedbackSubmitted }) => {
  const [loadingMessageId, setLoadingMessageId] = useState(null);
  const [openMenuId, setOpenMenuId] = useState(null);
  const menuRef = useRef(null);

  /**
   * Determine the final label for a message
   * Priority: user_label > prediction
   */
  const getFinalLabel = (message) => {
    return message.user_label ? message.user_label : message.prediction;
  };

  /**
   * Filter messages based on active tab using final label
   * ALL MESSAGES ARE PERMANENT - NO AUTO REMOVAL
   */
  const filteredMessages = messages.filter(msg => {
    const finalLabel = getFinalLabel(msg);
    return activeTab === 'inbox' ? finalLabel === 'ham' : finalLabel === 'spam';
  });

  /**
   * Format timestamp to readable format
   */
  const formatTime = (timestamp) => {
    const date = new Date(timestamp);
    const now = new Date();
    const diffInSeconds = Math.floor((now - date) / 1000);
    
    if (diffInSeconds < 60) return 'Just now';
    if (diffInSeconds < 3600) return `${Math.floor(diffInSeconds / 60)}m ago`;
    if (diffInSeconds < 86400) return `${Math.floor(diffInSeconds / 3600)}h ago`;
    
    return date.toLocaleDateString('en-US', { 
      month: 'short', 
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  /**
   * Close menu when clicking outside
   */
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (menuRef.current && !menuRef.current.contains(event.target)) {
        setOpenMenuId(null);
      }
    };

    document.addEventListener('mousedown', handleClickOutside);
    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, []);

  /**
   * Toggle dropdown menu
   */
  const toggleMenu = (messageId) => {
    setOpenMenuId(openMenuId === messageId ? null : messageId);
  };

  /**
   * Handle user feedback submission
   */
  const handleFeedback = async (messageId, currentFinalLabel) => {
    try {
      setLoadingMessageId(messageId);
      setOpenMenuId(null); // Close menu
      
      // Determine new label (opposite of current final label)
      const userLabel = currentFinalLabel === 'spam' ? 'ham' : 'spam';
      
      // Submit feedback to backend
      const response = await submitFeedback(messageId, userLabel);
      
      // Notify parent component to update state
      // This will cause message to move to correct tab
      if (onFeedbackSubmitted) {
        onFeedbackSubmitted(response);
      }
      
    } catch (error) {
      console.error('Error submitting feedback:', error);
      alert('Failed to submit feedback. Please try again.');
    } finally {
      setLoadingMessageId(null);
    }
  };

  /**
   * Get display badge text and style based on final label
   */
  const getDisplayBadge = (message) => {
    const finalLabel = getFinalLabel(message);
    
    if (finalLabel === 'spam') {
      return {
        text: '🚫 Spam',
        className: 'spam'
      };
    } else {
      return {
        text: '✓ Safe',
        className: 'ham'
      };
    }
  };

  return (
    <div className="message-list">
      <div className="message-list-header">
        <h2>{activeTab === 'inbox' ? 'Inbox Messages' : 'Spam Messages'}</h2>
        <span className="message-count">{filteredMessages.length} messages</span>
      </div>
      
      <div className="messages-container">
        {filteredMessages.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon">
              {activeTab === 'inbox' ? '📭' : '✨'}
            </div>
            <p className="empty-text">
              {activeTab === 'inbox' 
                ? 'No messages in inbox yet' 
                : 'No spam messages found'}
            </p>
          </div>
        ) : (
          filteredMessages.map((message) => {
            const finalLabel = getFinalLabel(message);
            const displayBadge = getDisplayBadge(message);
            const isMenuOpen = openMenuId === message.id;
            const isLoading = loadingMessageId === message.id;
            
            return (
              <div 
                key={message.id} 
                className={`message-card ${finalLabel}`}
              >
                <div className="message-header">
                  <div className="message-header-left">
                    <span className={`badge ${displayBadge.className}`}>
                      {displayBadge.text}
                    </span>
                  </div>
                  
                  <div className="message-header-right">
                    <span className="message-time">
                      {formatTime(message.created_at)}
                    </span>
                    
                    {/* 3-Dot Menu Button */}
                    <div className="menu-container" ref={isMenuOpen ? menuRef : null}>
                      <button 
                        className={`menu-button ${isLoading ? 'loading' : ''}`}
                        onClick={() => toggleMenu(message.id)}
                        disabled={isLoading}
                        title="Options"
                      >
                        {isLoading ? (
                          <span className="spinner-tiny"></span>
                        ) : (
                          '⋮'
                        )}
                      </button>
                      
                      {/* Dropdown Menu */}
                      {isMenuOpen && !isLoading && (
                        <div className="dropdown-menu">
                          <button
                            className={`dropdown-item ${finalLabel === 'spam' ? 'mark-ham' : 'mark-spam'}`}
                            onClick={() => handleFeedback(message.id, finalLabel)}
                          >
                            {finalLabel === 'spam' ? (
                              <>
                                <span className="dropdown-icon">✓</span>
                                Mark as Not Spam
                              </>
                            ) : (
                              <>
                                <span className="dropdown-icon">🚫</span>
                                Mark as Spam
                              </>
                            )}
                          </button>
                        </div>
                      )}
                    </div>
                  </div>
                </div>
                
                <div className="message-text">
                  {message.message_text}
                </div>
              </div>
            );
          })
        )}
      </div>
    </div>
  );
};

export default MessageList;