# 🛠️ Setup & Installation Guide

Comprehensive guide for setting up the Hospital Management System in development and production environments.

## Table of Contents
- [Prerequisites](#prerequisites)
- [Backend Setup](#backend-setup)
- [Frontend Setup](#frontend-setup)
- [Database Setup](#database-setup)
- [Environment Configuration](#environment-configuration)
- [Troubleshooting](#troubleshooting)
- [Production Deployment](#production-deployment)

## Prerequisites

### System Requirements
- **OS**: Windows, macOS, or Linux
- **RAM**: 2GB minimum (4GB recommended)
- **Storage**: 500MB for dependencies

### Required Software
- **Python 3.8** or higher ([Download](https://www.python.org/downloads/))
- **Node.js 16+** ([Download](https://nodejs.org/))
- **Git** ([Download](https://git-scm.com/))
- **Visual Studio Code** (Optional, recommended)

### Verify Installation
```bash
# Check Python
python --version
# Output: Python 3.x.x

# Check Node.js
node --version
npm --version
# Output: v16.x.x or higher

# Check Git
git --version
# Output: git version 2.x.x
```

## Backend Setup

### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/hospital-management-system.git
cd hospital-management-system
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Python Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**requirements.txt** includes:
- Flask 3.0.3
- Flask-SQLAlchemy 3.1.1
- Flask-JWT-Extended 4.6.0
- Flask-Bcrypt 1.0.1
- Flask-CORS 6.0.2
- Flask-Migrate 4.0.7
- python-dotenv

### Step 4: Configure Environment Variables

Create `.env` file in project root:

```bash
# Flask Configuration
FLASK_ENV=development
FLASK_APP=run.py
FLASK_DEBUG=1

# Database
DATABASE_URL=sqlite:///instance/hospital_ms.db

# JWT Configuration
JWT_SECRET_KEY=your-super-secret-key-change-this-in-production
JWT_ACCESS_TOKEN_EXPIRES=86400

# Server
SERVER_PORT=5000
SERVER_HOST=0.0.0.0
```

**Security Note:** Change `JWT_SECRET_KEY` to a strong random string in production!

### Step 5: Initialize Database

```bash
# Create tables
python init_db.py

# Seed demo data
python seed_db.py
```

Expected output:
```
✅ Database initialized successfully
✅ Sample data seeded (5 users, 2 patients, etc.)
```

### Step 6: Run Backend Server

```bash
python run.py
```

Expected output:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

Backend is now accessible at: **http://localhost:5000**

## Frontend Setup

### Step 1: Navigate to Frontend Directory
```bash
cd frontend
```

### Step 2: Install Dependencies
```bash
npm install
```

This installs all packages from `package.json`:
- Vue 3.4.21
- Vite 5.1.0
- Tailwind CSS 3.4.1
- Pinia 2.1.7
- Vue Router 4.3.2
- Axios 1.6.5

### Step 3: Configure API Connection

Edit `frontend/src/services/api.js`:

```javascript
const API_BASE_URL = 'http://localhost:5000/api'
```

For production, change to:
```javascript
const API_BASE_URL = 'https://api.yourdomain.com/api'
```

### Step 4: Run Development Server

```bash
npm run dev
```

Expected output:
```
VITE v5.4.21  ready in 2000 ms
➜  Local:   http://localhost:3000/
```

Frontend is now accessible at: **http://localhost:3000**

### Step 5: Build for Production

```bash
npm run build
```

This creates an optimized build in the `dist/` directory.

## Database Setup

### Automatic Setup

```bash
# Initialize and seed in one command
python init_db.py && python seed_db.py
```

### Manual Setup

```bash
# Create database only (empty)
python -c "from app import create_app, db; app = create_app(); db.create_all()"

# Seed with demo data
python seed_db.py
```

### Reset Database

```bash
# Remove database file
rm instance/hospital_ms.db

# Reinitialize
python init_db.py
python seed_db.py
```

### Database Location
```
instance/hospital_ms.db
```

**Important:** This file should be backed up regularly.

## Environment Configuration

### Development Configuration

```python
# config/config.py
class DevelopmentConfig:
    DEBUG = True
    TESTING = False
    SQLALCHEMY_ECHO = True
    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

### Production Configuration

```python
class ProductionConfig:
    DEBUG = False
    TESTING = False
    SQLALCHEMY_ECHO = False
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
```

### Testing Configuration

```python
class TestingConfig:
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    JWT_SECRET_KEY = 'test-secret-key'
```

## Troubleshooting

### Issue: Port Already in Use

**Error:** `Address already in use`

**Solution:**
```bash
# Find process using port 5000
# Windows:
netstat -ano | findstr :5000

# macOS/Linux:
lsof -i :5000

# Kill process
# Windows:
taskkill /PID <PID> /F

# macOS/Linux:
kill -9 <PID>
```

### Issue: Python Module Not Found

**Error:** `ModuleNotFoundError: No module named 'flask'`

**Solution:**
```bash
# Activate virtual environment first
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Reinstall requirements
pip install -r requirements.txt
```

### Issue: SQLite Database Locked

**Error:** `database is locked`

**Solution:**
```bash
# Close all connections to database
# Remove lock files if they exist:
rm instance/*.db-wal
rm instance/*.db-shm

# Restart server
python run.py
```

### Issue: Frontend Cannot Connect to Backend

**Error:** `CORS error` or `Connection refused`

**Solution:**
```bash
# Verify backend is running on port 5000
curl http://localhost:5000/api/health

# Check frontend API configuration
# frontend/src/services/api.js

# Verify both services are running:
# Backend: http://localhost:5000
# Frontend: http://localhost:3000
```

### Issue: JWT Token Invalid

**Error:** `401 Unauthorized`

**Solution:**
```bash
# Clear browser localStorage
# In browser console:
localStorage.clear()

# Login again

# If issue persists, verify JWT_SECRET_KEY matches in .env
```

## Production Deployment

### Backend Deployment

#### Using Gunicorn (Recommended)

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

#### Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "run:app"]
```

Build and run:
```bash
docker build -t hospital-ms-backend .
docker run -p 5000:5000 hospital-ms-backend
```

### Frontend Deployment

#### Static Hosting (Netlify, Vercel, GitHub Pages)

```bash
# Build production bundle
npm run build

# Deploy dist/ folder to hosting service
```

#### Docker Deployment

Create `frontend/Dockerfile`:
```dockerfile
FROM node:16-alpine as build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

### Environment Variables for Production

Update `.env` for production:

```bash
FLASK_ENV=production
FLASK_DEBUG=0
JWT_SECRET_KEY=your-very-strong-random-key
DATABASE_URL=postgresql://user:password@localhost/hospital_ms
CORS_ORIGINS=https://yourdomain.com
```

### Database Migration for Production

Use PostgreSQL instead of SQLite:

```bash
# Install PostgreSQL adapter
pip install psycopg2-binary

# Update DATABASE_URL in .env
DATABASE_URL=postgresql://user:password@localhost:5432/hospital_ms

# Run migrations
flask db upgrade
```

### Security Checklist

- [ ] Change `JWT_SECRET_KEY` to strong random value
- [ ] Enable HTTPS/SSL certificate
- [ ] Set `FLASK_DEBUG=0`
- [ ] Use PostgreSQL instead of SQLite
- [ ] Enable CORS only for your domain
- [ ] Set secure cookie flags
- [ ] Regular database backups
- [ ] Monitor logs for errors
- [ ] Update dependencies regularly
- [ ] Use environment variables for secrets

### Health Check

```bash
# Verify backend is running
curl http://localhost:5000/api/health

# Expected response:
# {"status": "ok", "system": "Jamii Hospital MS"}
```

## Next Steps

1. ✅ Backend running on http://localhost:5000
2. ✅ Frontend running on http://localhost:3000
3. 📝 Login with demo credentials
4. 🧪 Test all modules
5. 📖 Read [API_DOCUMENTATION.md](./API_DOCUMENTATION.md)
6. 🏗️ Review [ARCHITECTURE.md](./ARCHITECTURE.md)

## Getting Help

- 📧 Email: support@hospitalsystem.dev
- 🐛 [GitHub Issues](https://github.com/yourusername/hospital-management-system/issues)
- 📚 [Documentation](./README.md)
