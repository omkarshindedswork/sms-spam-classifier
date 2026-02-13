# 📦 Installation Guide - SMS Spam Classifier

This guide provides step-by-step instructions to install and run the SMS Spam Classifier application.

## 🔍 Quick Start Checklist

- [ ] PostgreSQL installed and running
- [ ] Python 3.8+ installed
- [ ] Node.js 16+ installed
- [ ] Git installed
- [ ] ML model files ready (spam_model.pkl, tfidf_vectorizer.pkl)

---

## 📋 Detailed Installation Steps

### Step 1: Install Prerequisites

#### 1.1 Install PostgreSQL

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

**macOS:**
```bash
brew install postgresql@15
brew services start postgresql@15
```

**Windows:**
- Download installer from [postgresql.org](https://www.postgresql.org/download/windows/)
- Run installer and follow setup wizard
- Remember the password you set for 'postgres' user

#### 1.2 Install Python

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

**macOS:**
```bash
brew install python@3.11
```

**Windows:**
- Download from [python.org](https://www.python.org/downloads/)
- Run installer (check "Add Python to PATH")

#### 1.3 Install Node.js

**Ubuntu/Debian:**
```bash
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install nodejs
```

**macOS:**
```bash
brew install node@18
```

**Windows:**
- Download from [nodejs.org](https://nodejs.org/)
- Run installer

### Step 2: Verify Installations

```bash
# Check PostgreSQL
psql --version

# Check Python
python3 --version

# Check Node.js
node --version
npm --version
```

---

## 🗄️ Step 3: Database Setup

### 3.1 Access PostgreSQL

```bash
# Linux/Mac
sudo -u postgres psql

# Windows (using PowerShell)
psql -U postgres
```

### 3.2 Create Database

Inside PostgreSQL shell:
```sql
CREATE DATABASE sms_spam_db;
\l                    -- List databases (verify creation)
\q                    -- Quit
```

### 3.3 Alternative: Use SQL Script

```bash
# From project root
psql -U postgres -f database_setup.sql
```

### 3.4 Test Connection

```bash
psql -U postgres -d sms_spam_db -c "SELECT 1;"
```

---

## 🐍 Step 4: Backend Setup

### 4.1 Navigate to Backend

```bash
cd backend
```

### 4.2 Create Virtual Environment

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 4.3 Install Python Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4.4 Configure Environment Variables

```bash
# Copy example file
cp .env.example .env

# Edit .env (use nano, vim, or any text editor)
nano .env
```

**.env contents:**
```env
DB_HOST=localhost
DB_NAME=sms_spam_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_PORT=5432
```

### 4.5 Add ML Model Files

**CRITICAL:** Place these files in `backend/model/`:
- `spam_model.pkl`
- `tfidf_vectorizer.pkl`

```bash
# Verify files exist
ls -la model/
```

### 4.6 Test Backend

```bash
python app.py
```

You should see:
```
=== SMS Spam Classifier API ===
Initializing database...
✓ ML model and vectorizer loaded successfully
✓ Database initialized successfully
✓ Database ready
Starting Flask server...
API available at: http://localhost:5000
```

Press `Ctrl+C` to stop.

---

## ⚛️ Step 5: Frontend Setup

### 5.1 Open New Terminal

Keep backend running, open a new terminal window.

### 5.2 Navigate to Frontend

```bash
cd frontend
```

### 5.3 Install Node Dependencies

```bash
npm install
```

This may take a few minutes.

### 5.4 Configure Environment

```bash
# Copy example file
cp .env.example .env
```

**.env contents:**
```env
REACT_APP_API_URL=http://localhost:5000
```

### 5.5 Start Frontend

```bash
npm start
```

Browser should automatically open to `http://localhost:3000`

---

## ✅ Step 6: Verification

### 6.1 Check Backend Health

Open browser or use curl:
```bash
curl http://localhost:5000/health
```

Expected response:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "vectorizer_loaded": true,
  "database_connected": true
}
```

### 6.2 Test Application

1. Open `http://localhost:3000` in browser
2. Type a test message: "Congratulations! You won $1000!"
3. Click "Classify Message"
4. Should see prediction result
5. Check message appears in Spam tab

---

## 🐛 Troubleshooting

### Issue: Database Connection Failed

**Error:** `connection refused` or `authentication failed`

**Solutions:**
1. Check PostgreSQL is running:
   ```bash
   # Linux
   sudo systemctl status postgresql
   
   # Mac
   brew services list
   ```

2. Verify credentials in `.env` file

3. Check PostgreSQL is listening:
   ```bash
   sudo netstat -plnt | grep postgres
   ```

### Issue: Module Not Found (Python)

**Error:** `ModuleNotFoundError: No module named 'flask'`

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: Model Files Not Found

**Error:** `FileNotFoundError: spam_model.pkl`

**Solution:**
1. Verify files exist in `backend/model/`
2. Check file names match exactly (case-sensitive)
3. Ensure files are valid pickle files

### Issue: Port Already in Use

**Error:** `Address already in use`

**Solution:**

For Backend (port 5000):
```bash
# Linux/Mac - find and kill process
lsof -ti:5000 | xargs kill -9

# Windows
netstat -ano | findstr :5000
taskkill /PID <process_id> /F
```

For Frontend (port 3000):
```bash
# Set different port
PORT=3001 npm start
```

### Issue: CORS Error in Browser

**Error:** `CORS policy: No 'Access-Control-Allow-Origin' header`

**Solutions:**
1. Verify Flask-CORS is installed: `pip list | grep Flask-CORS`
2. Check backend is running on port 5000
3. Verify `REACT_APP_API_URL` in frontend `.env`
4. Restart both frontend and backend

### Issue: Empty Messages List

**Possible causes:**
1. Backend not running
2. Database connection issue
3. No messages sent yet

**Solutions:**
1. Check backend logs
2. Send a test message
3. Verify `/messages` endpoint: `curl http://localhost:5000/messages`

---

## 🔄 Starting Fresh

If you need to reset everything:

### Reset Database
```bash
psql -U postgres
DROP DATABASE sms_spam_db;
CREATE DATABASE sms_spam_db;
\q
```

### Reset Backend
```bash
cd backend
deactivate           # Exit virtual environment
rm -rf venv          # Remove virtual environment
python3 -m venv venv # Create new environment
source venv/bin/activate
pip install -r requirements.txt
```

### Reset Frontend
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

---

## 📞 Getting Help

1. **Check Logs:**
   - Backend: Terminal where `python app.py` is running
   - Frontend: Terminal where `npm start` is running
   - Browser: Open DevTools Console (F12)

2. **Test API Endpoints:**
   ```bash
   # Health check
   curl http://localhost:5000/health
   
   # Get messages
   curl http://localhost:5000/messages
   
   # Test prediction
   curl -X POST http://localhost:5000/predict \
     -H "Content-Type: application/json" \
     -d '{"message": "Test message"}'
   ```

3. **Verify Services:**
   ```bash
   # Check PostgreSQL
   sudo systemctl status postgresql
   
   # Check if ports are listening
   netstat -tulpn | grep -E '5000|3000'
   ```

---

## ✨ Success Indicators

You've successfully installed when:

- ✅ Backend shows "API available at: http://localhost:5000"
- ✅ Frontend opens in browser at http://localhost:3000
- ✅ Health endpoint returns all `true` values
- ✅ Test message gets classified correctly
- ✅ Messages appear in Inbox or Spam tabs

---

**Need more help?** Check the main README.md or create an issue on GitHub.
