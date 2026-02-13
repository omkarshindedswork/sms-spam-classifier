# 🚀 SMS Spam Classifier - Full Stack Application

A professional, production-ready SMS Spam Classifier web application with AI-powered spam detection. Built with React, Flask, and PostgreSQL.

![Tech Stack](https://img.shields.io/badge/React-18.2.0-61dafb?logo=react)
![Flask](https://img.shields.io/badge/Flask-3.0.0-000000?logo=flask)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-336791?logo=postgresql)

## 📋 Features

- ✅ **Real-time Spam Detection** - AI-powered classification using pre-trained ML model
- ✅ **Modern UI/UX** - Clean, professional black theme with smooth animations
- ✅ **Dual Message Views** - Separate Inbox and Spam tabs for organized viewing
- ✅ **Persistent Storage** - PostgreSQL database for message history
- ✅ **Responsive Design** - Fully responsive across desktop, tablet, and mobile
- ✅ **REST API** - Clean RESTful API architecture
- ✅ **Error Handling** - Comprehensive error handling and user feedback

## 🎯 Tech Stack

### Frontend
- React 18.2.0 (Functional Components + Hooks)
- Axios for API communication
- Modern CSS3 with animations
- Fully responsive design

### Backend
- Python Flask 3.0.0
- Scikit-learn for ML model
- Flask-CORS for cross-origin requests
- PostgreSQL for data persistence

### Database
- PostgreSQL 15+
- Indexed queries for optimal performance

## 📁 Project Structure

```
sms-spam-app/
│
├── backend/
│   ├── app.py                      # Flask application
│   ├── database.py                 # Database operations
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example               # Environment variables template
│   └── model/
│       ├── spam_model.pkl         # Pre-trained ML model (YOU MUST ADD)
│       └── tfidf_vectorizer.pkl   # TF-IDF vectorizer (YOU MUST ADD)
│
├── frontend/
│   ├── package.json               # Node dependencies
│   ├── .env.example              # Frontend environment variables
│   ├── public/
│   │   └── index.html            # HTML template
│   └── src/
│       ├── App.js                # Main application component
│       ├── index.js              # React entry point
│       ├── styles.css            # Global styles
│       ├── components/
│       │   ├── Sidebar.js        # Navigation sidebar
│       │   ├── MessageList.js    # Message display component
│       │   └── MessageInput.js   # Message input component
│       └── services/
│           └── api.js            # API service layer
│
└── README.md                      # This file
```

## 🔧 Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** (v16 or higher) - [Download](https://nodejs.org/)
- **Python** (v3.8 or higher) - [Download](https://www.python.org/)
- **PostgreSQL** (v15 or higher) - [Download](https://www.postgresql.org/)
- **Git** - [Download](https://git-scm.com/)

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd sms-spam-app
```

### 2. Database Setup

#### Start PostgreSQL

```bash
# On Linux/Mac
sudo service postgresql start

# On Windows (if installed as service)
# PostgreSQL should start automatically
```

#### Create Database

```bash
# Login to PostgreSQL
psql -U postgres

# Inside PostgreSQL shell
CREATE DATABASE sms_spam_db;

# Verify database was created
\l

# Exit PostgreSQL shell
\q
```

### 3. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env

# Edit .env with your database credentials (optional if using defaults)
```

#### ⚠️ **IMPORTANT: Add Your ML Models**

You must place your pre-trained model files in the `backend/model/` directory:

- `spam_model.pkl` - Your trained spam classification model
- `tfidf_vectorizer.pkl` - Your TF-IDF vectorizer

**These files are required for the application to work!**

### 4. Frontend Setup

```bash
# Navigate to frontend directory (from project root)
cd frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env

# The .env file should contain:
# REACT_APP_API_URL=http://localhost:5000
```

## 🎬 Running the Application

### Start Backend Server

```bash
# From backend directory with virtual environment activated
cd backend
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate     # On Windows

python app.py
```

Backend will run on: **http://localhost:5000**

You should see:
```
=== SMS Spam Classifier API ===
Initializing database...
✓ Database ready
Starting Flask server...
API available at: http://localhost:5000
```

### Start Frontend Application

Open a new terminal:

```bash
# From frontend directory
cd frontend
npm start
```

Frontend will run on: **http://localhost:3000**

The browser should automatically open to the application.

## 🔌 API Endpoints

### 1. Health Check
```http
GET /health
```
Response:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "vectorizer_loaded": true,
  "database_connected": true
}
```

### 2. Predict Message
```http
POST /predict
Content-Type: application/json

{
  "message": "Congratulations! You've won a free iPhone. Click here to claim."
}
```
Response:
```json
{
  "prediction": "spam",
  "message_id": 1,
  "timestamp": "2024-02-11T10:30:00.000Z"
}
```

### 3. Get All Messages
```http
GET /messages
```
Response:
```json
{
  "messages": [
    {
      "id": 1,
      "message_text": "Hello, how are you?",
      "prediction": "ham",
      "created_at": "2024-02-11T10:30:00.000Z"
    }
  ],
  "count": 1
}
```

### 4. Get Statistics
```http
GET /stats
```
Response:
```json
{
  "total": 100,
  "spam": 25,
  "ham": 75,
  "spam_percentage": 25.0
}
```

## 🗄️ Database Schema

```sql
CREATE TABLE messages (
    id SERIAL PRIMARY KEY,
    message_text TEXT NOT NULL,
    prediction VARCHAR(10) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_created_at ON messages(created_at DESC);
```

## 🎨 UI Features

### Left Panel
- **Sidebar Navigation**: Toggle between Inbox and Spam tabs
- **Message Counter**: Shows count of messages in each category
- **Message List**: Displays filtered messages with:
  - Color-coded badges (Green for Ham, Red for Spam)
  - Timestamp (relative time format)
  - Message preview
  - Hover animations

### Right Panel
- **Message Input**: Text area for entering messages
- **Classify Button**: Sends message for prediction
- **Prediction Result**: Animated result display
- **Loading State**: Spinner while processing
- **Error Handling**: User-friendly error messages

## 🎯 Usage Guide

1. **Send a Test Message**
   - Type or paste a message in the text area
   - Click "Classify Message"
   - Wait for prediction result

2. **View Messages**
   - Click "Inbox" to see legitimate messages (Ham)
   - Click "Spam" to see spam messages
   - Messages are sorted by newest first

3. **Message Details**
   - Each message shows classification badge
   - Timestamp shows how long ago it was sent
   - Hover over messages for highlight effect

## 🔒 Environment Variables

### Backend (.env)
```env
DB_HOST=localhost
DB_NAME=sms_spam_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_PORT=5432
```

### Frontend (.env)
```env
REACT_APP_API_URL=http://localhost:5000
```

## 🐛 Troubleshooting

### Database Connection Error
```
Solution: Ensure PostgreSQL is running and credentials are correct in .env
```

### Model Not Found Error
```
Solution: Place spam_model.pkl and tfidf_vectorizer.pkl in backend/model/ directory
```

### CORS Error
```
Solution: Ensure Flask-CORS is installed and backend is running on port 5000
```

### Port Already in Use
```
Solution: 
Backend - Change port in app.py: app.run(port=5001)
Frontend - Set PORT=3001 in frontend/.env
```

## 📝 Development Tips

### Hot Reload
- Frontend automatically reloads on code changes
- Backend requires restart for changes (set `debug=True` in app.py)

### Debugging
- Check browser console for frontend errors
- Check terminal for backend errors
- Use `/health` endpoint to verify backend status

### Code Quality
- Frontend: Clean component separation, proper prop passing
- Backend: Error handling, input validation, database transactions
- Database: Indexed queries, proper data types

## 🚀 Production Deployment

### Frontend
```bash
cd frontend
npm run build
# Deploy build/ directory to hosting service
```

### Backend
- Use production WSGI server (gunicorn)
- Set environment variables securely
- Use production-grade PostgreSQL instance
- Enable HTTPS
- Set up proper CORS origins

## 📊 Performance Optimization

- Database queries are indexed for fast retrieval
- API responses are cached where applicable
- Frontend uses React.memo for component optimization
- Lazy loading for large message lists

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 👥 Support

For issues and questions:
- Open an issue on GitHub
- Check existing issues for solutions
- Review troubleshooting section

## 🎉 Acknowledgments

- Scikit-learn for ML capabilities
- React team for the frontend framework
- Flask team for the backend framework
- PostgreSQL for reliable data storage

---

**Built with ❤️ for production use**
