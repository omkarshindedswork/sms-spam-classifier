-- SMS Spam Classifier Database Setup
-- Run this script to manually set up the database

-- Create database (run as postgres user)
CREATE DATABASE sms_spam_db;

-- Connect to the database
\c sms_spam_db;

-- Create messages table
CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    message_text TEXT NOT NULL,
    prediction VARCHAR(10) NOT NULL CHECK (prediction IN ('spam', 'ham')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index for faster queries
CREATE INDEX IF NOT EXISTS idx_created_at ON messages(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_prediction ON messages(prediction);

-- Grant privileges (adjust username as needed)
GRANT ALL PRIVILEGES ON DATABASE sms_spam_db TO postgres;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO postgres;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO postgres;

-- Verify table creation
\dt

-- Display table structure
\d messages

-- Success message
SELECT 'Database setup completed successfully!' as status;
