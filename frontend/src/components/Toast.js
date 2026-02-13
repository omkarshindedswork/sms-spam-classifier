import React, { useEffect } from 'react';

const Toast = ({ message, type, onClose }) => {
  useEffect(() => {
    // Auto-hide toast after 7 seconds
    const timer = setTimeout(() => {
      onClose();
    }, 7000);

    return () => clearTimeout(timer);
  }, [onClose]);

  return (
    <div className={`toast toast-${type}`}>
      <div className="toast-content">
        <span className="toast-icon">
          {type === 'spam' ? '🚫' : '✅'}
        </span>
        <div className="toast-text">
          <p className="toast-title">
            {type === 'spam' ? 'Spam Detected' : 'Safe Message'}
          </p>
          <p className="toast-message">{message}</p>
        </div>
      </div>
      <button className="toast-close" onClick={onClose}>
        ✕
      </button>
    </div>
  );
};

export default Toast;