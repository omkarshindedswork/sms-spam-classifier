import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000, // 10 seconds timeout
});

/**
 * Predict if a message is spam or ham
 * @param {string} message - The message text to classify
 * @returns {Promise} - Prediction result
 */
export const predictMessage = async (message) => {
  try {
    const response = await api.post('/predict', { message });
    return response.data;
  } catch (error) {
    console.error('Prediction API error:', error);
    throw error.response?.data || { error: 'Failed to connect to server' };
  }
};

/**
 * Get all messages from the database
 * @returns {Promise} - List of all messages
 */
export const getAllMessages = async () => {
  try {
    const response = await api.get('/messages');
    return response.data;
  } catch (error) {
    console.error('Get messages API error:', error);
    throw error.response?.data || { error: 'Failed to retrieve messages' };
  }
};

/**
 * Get statistics about messages
 * @returns {Promise} - Message statistics
 */
export const getStats = async () => {
  try {
    const response = await api.get('/stats');
    return response.data;
  } catch (error) {
    console.error('Get stats API error:', error);
    throw error.response?.data || { error: 'Failed to retrieve statistics' };
  }
};

/**
 * Submit user feedback for a message
 * @param {number} messageId - The ID of the message
 * @param {string} userLabel - User's classification ('spam' or 'ham')
 * @returns {Promise} - Updated message data
 */
export const submitFeedback = async (messageId, userLabel) => {
  try {
    const response = await api.put(`/feedback/${messageId}`, {
      user_label: userLabel
    });
    return response.data;
  } catch (error) {
    console.error('Submit feedback API error:', error);
    throw error.response?.data || { error: 'Failed to submit feedback' };
  }
};

/**
 * Get feedback statistics
 * @returns {Promise} - Feedback statistics
 */
export const getFeedbackStatistics = async () => {
  try {
    const response = await api.get('/feedback/statistics');
    return response.data;
  } catch (error) {
    console.error('Get feedback statistics API error:', error);
    throw error.response?.data || { error: 'Failed to retrieve feedback statistics' };
  }
};

/**
 * Get messages with feedback for retraining
 * @returns {Promise} - Messages for retraining
 */
export const getRetrainingData = async () => {
  try {
    const response = await api.get('/retraining/data');
    return response.data;
  } catch (error) {
    console.error('Get retraining data API error:', error);
    throw error.response?.data || { error: 'Failed to retrieve retraining data' };
  }
};

/**
 * Health check
 * @returns {Promise} - Server health status
 */
export const healthCheck = async () => {
  try {
    const response = await api.get('/health');
    return response.data;
  } catch (error) {
    console.error('Health check error:', error);
    throw error;
  }
};

export default api;