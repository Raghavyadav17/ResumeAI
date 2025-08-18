# 🛠️ FAANG Resume Analyzer - Setup Guide

This guide will walk you through setting up the FAANG Resume Analyzer on your local machine.

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** (version 18 or higher) - [Download here](https://nodejs.org/)
- **Python** (version 3.8 or higher) - [Download here](https://www.python.org/)
- **Git** - [Download here](https://git-scm.com/)
- **npm** (comes with Node.js)

## 🚀 Installation Steps

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd resume-analyzer
```

### Step 2: Set Up the Frontend (React/Next.js)

1. **Install dependencies:**
```bash
npm install
```

2. **Verify the installation:**
```bash
npm run build
```

### Step 3: Set Up the Backend (Python/FastAPI)

1. **Navigate to the backend directory:**
```bash
cd backend
```

2. **Create a virtual environment:**
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

4. **Install the spaCy language model:**
```bash
python -m spacy download en_core_web_sm
```

5. **Create environment file (optional):**
```bash
cp env.example .env
# Edit .env with your preferred settings
```

### Step 4: Verify Installation

1. **Test the backend:**
```bash
# Make sure you're in the backend directory with venv activated
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
You should see: "Application startup complete" and the server running on http://localhost:8000

2. **In a new terminal, test the frontend:**
```bash
# Navigate back to the root directory
cd ..
npm run dev
```
You should see: "Ready - started server on 0.0.0.0:3000"

3. **Open your browser:**
Navigate to `http://localhost:3000` and you should see the FAANG Resume Analyzer interface.

## 🎯 Running the Application

### Development Mode

1. **Start the backend (Terminal 1):**
```bash
cd backend
# Activate virtual environment
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

2. **Start the frontend (Terminal 2):**
```bash
npm run dev
```

3. **Access the application:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Production Mode

1. **Build the frontend:**
```bash
npm run build
npm start
```

2. **Run the backend in production:**
```bash
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. Python Virtual Environment Issues

**Problem:** Can't activate virtual environment
```bash
# Solution for Windows PowerShell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Alternative: Use Command Prompt instead of PowerShell
cmd
cd backend
venv\Scripts\activate
```

#### 2. spaCy Model Download Fails

**Problem:** `python -m spacy download en_core_web_sm` fails
```bash
# Solution: Download manually
pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.7.1/en_core_web_sm-3.7.1-py3-none-any.whl
```

#### 3. Port Already in Use

**Problem:** Port 3000 or 8000 already in use
```bash
# Kill processes on port (Windows)
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Kill processes on port (macOS/Linux)
lsof -ti:3000 | xargs kill -9
```

#### 4. CORS Issues

**Problem:** Frontend can't connect to backend
- Ensure backend is running on port 8000
- Check `next.config.js` for correct API rewrites
- Verify CORS settings in backend `main.py`

#### 5. Module Import Errors

**Problem:** Python modules not found
```bash
# Ensure you're in the virtual environment
which python  # Should show venv path

# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

#### 6. File Upload Issues

**Problem:** Resume files not uploading
- Check file size (must be under 10MB)
- Verify file format (PDF, DOC, DOCX only)
- Ensure backend has write permissions

## 🧪 Testing Your Setup

### Test the Backend API

1. **Health check:**
```bash
curl http://localhost:8000/
```

2. **Test file upload endpoint:**
```bash
curl -X POST "http://localhost:8000/health" -H "Content-Type: application/json"
```

### Test the Frontend

1. Open http://localhost:3000
2. Try uploading a sample resume (PDF or DOCX)
3. Add a sample job description
4. Click "Analyze Resume"
5. Verify you get analysis results

## 📝 Configuration Options

### Backend Configuration

Edit `backend/.env` for custom settings:
- `MAX_FILE_SIZE`: Maximum upload size (default: 10MB)
- `ALLOWED_ORIGINS`: Frontend domains for CORS
- `DEBUG`: Enable/disable debug mode

### Frontend Configuration

Edit `next.config.js` for:
- API proxy settings
- Build optimizations
- Environment-specific configurations

## 🚀 Deployment

### Local Network Access

To access from other devices on your network:

1. **Find your local IP:**
```bash
# Windows
ipconfig

# macOS/Linux
ifconfig
```

2. **Start servers with your IP:**
```bash
# Backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Frontend
npm run dev -- --hostname 0.0.0.0
```

3. **Access from other devices:**
- Frontend: http://YOUR_IP:3000
- Backend: http://YOUR_IP:8000

### Cloud Deployment

For production deployment, see the main README.md file for detailed cloud deployment instructions.

## 📞 Getting Help

If you encounter issues not covered here:

1. Check the troubleshooting section above
2. Review the logs in your terminal
3. Verify all prerequisites are correctly installed
4. Check the [GitHub Issues](../../issues) page
5. Create a new issue with:
   - Your operating system
   - Node.js and Python versions
   - Complete error messages
   - Steps to reproduce the problem

## ✅ Success Checklist

- [ ] Node.js and Python installed
- [ ] Repository cloned
- [ ] Frontend dependencies installed (`npm install`)
- [ ] Python virtual environment created and activated
- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] spaCy model downloaded
- [ ] Backend starts without errors (port 8000)
- [ ] Frontend starts without errors (port 3000)
- [ ] Can upload and analyze a resume
- [ ] Analysis results display correctly

---

**🎉 Congratulations! Your FAANG Resume Analyzer is now ready to help optimize resumes for top tech companies!**
