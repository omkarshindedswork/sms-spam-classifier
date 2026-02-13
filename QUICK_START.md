# ⚡ Quick Start Guide

Get the SMS Spam Classifier running in 5 minutes!

## Prerequisites
- Python 3.8+
- Node.js 16+
- PostgreSQL 15+

## 🚀 5-Minute Setup

### 1. Database Setup (1 minute)
```bash
# Create database
psql -U postgres
CREATE DATABASE sms_spam_db;
\q
```

### 2. Backend Setup (2 minutes)
```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env

# Create sample models (for testing only!)
python create_sample_models.py

# Start backend
python app.py
```

Backend should now be running on **http://localhost:5000**

### 3. Frontend Setup (2 minutes)
Open a **new terminal**:

```bash
cd frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env

# Start frontend
npm start
```

Frontend should open automatically at **http://localhost:3000**

## ✅ You're Done!

The application should now be running. Try sending a test message:
- Type: "Congratulations! You won $1000!"
- Click "Classify Message"
- See it appear in the Spam tab

## 📝 Important Notes

1. **Sample Models**: The `create_sample_models.py` script creates basic models for testing. For production, replace with properly trained models.

2. **Database Password**: Default is `postgres`. Change in `backend/.env` if different.

3. **Ports**: Backend uses 5000, Frontend uses 3000. Make sure these ports are available.

## 🐛 Quick Troubleshooting

**Backend won't start?**
- Check PostgreSQL is running: `sudo systemctl status postgresql`
- Verify .env credentials match your PostgreSQL setup

**Frontend can't connect?**
- Ensure backend is running on port 5000
- Check `REACT_APP_API_URL` in `frontend/.env`

**Model errors?**
- Run `python create_sample_models.py` again
- Check files exist in `backend/model/`

## 📚 Next Steps

- Read full [README.md](README.md) for detailed features
- Check [INSTALLATION.md](INSTALLATION.md) for comprehensive setup
- Replace sample models with trained models for production

---

**Need help?** Check the troubleshooting sections in INSTALLATION.md
