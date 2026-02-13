import React from 'react';

const Sidebar = ({ activeTab, setActiveTab, hamCount, spamCount }) => {
  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <h1 className="app-title">SMS Classifier</h1>
        <p className="app-subtitle">AI-Powered Spam Detection</p>
      </div>
      
      <div className="tabs">
        <button
          className={`tab ${activeTab === 'inbox' ? 'active' : ''}`}
          onClick={() => setActiveTab('inbox')}
        >
          <span className="tab-icon">📥</span>
          <div className="tab-content">
            <span className="tab-label">Inbox</span>
            <span className="tab-count">{hamCount}</span>
          </div>
        </button>
        
        <button
          className={`tab ${activeTab === 'spam' ? 'active' : ''}`}
          onClick={() => setActiveTab('spam')}
        >
          <span className="tab-icon">🚫</span>
          <div className="tab-content">
            <span className="tab-label">Spam</span>
            <span className="tab-count">{spamCount}</span>
          </div>
        </button>
      </div>
    </div>
  );
};

export default Sidebar;
