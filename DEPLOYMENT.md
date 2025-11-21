# 🚀 Deployment Guide - IntelliMeal

## Part 1: Git Setup & Push

### Step 1: Initialize Git Repository (if not already done)

```bash
git init
```

### Step 2: Add All Files

```bash
git add .
```

### Step 3: Create Initial Commit

```bash
git commit -m "Initial commit: IntelliMeal MVP"
```

### Step 4: Add Remote Repository

If you have a GitHub/GitLab/Bitbucket repository:

```bash
# For GitHub
git remote add origin https://github.com/YOUR_USERNAME/IntelliMeal.git

# Or using SSH
git remote add origin git@github.com:YOUR_USERNAME/IntelliMeal.git
```

### Step 5: Push to Remote

```bash
git branch -M main
git push -u origin main
```

## Part 2: Deploy to Production

### Option 1: Railway (Recommended - Easy & Free)

1. **Sign up** at [railway.app](https://railway.app)
2. **Install Railway CLI**:
   ```bash
   npm i -g @railway/cli
   ```
3. **Login**:
   ```bash
   railway login
   ```
4. **Initialize project**:
   ```bash
   railway init
   ```
5. **Add environment variables** in Railway dashboard:
   - `SECRET_KEY` (generate a new one)
   - `DEBUG=False`
   - `ALLOWED_HOSTS=your-app.railway.app`
6. **Deploy**:
   ```bash
   railway up
   ```

### Option 2: Render (Free Tier Available)

1. **Sign up** at [render.com](https://render.com)
2. **Create new Web Service**
3. **Connect your GitHub repository**
4. **Configure**:
   - Build Command: `pip install -r requirements.txt && python manage.py migrate`
   - Start Command: `gunicorn intellimeal.wsgi:application`
5. **Add environment variables**:
   - `SECRET_KEY`
   - `DEBUG=False`
   - `ALLOWED_HOSTS=your-app.onrender.com`
6. **Deploy** automatically on git push

### Option 3: PythonAnywhere (Free Tier)

1. **Sign up** at [pythonanywhere.com](https://www.pythonanywhere.com)
2. **Upload your code** via Git or files
3. **Create Web App** in dashboard
4. **Configure WSGI file** to point to your Django app
5. **Set environment variables** in Web tab
6. **Reload** the app

### Option 4: Heroku (Paid, but has free alternatives)

1. **Install Heroku CLI**
2. **Login**: `heroku login`
3. **Create app**: `heroku create your-app-name`
4. **Add PostgreSQL**: `heroku addons:create heroku-postgresql:hobby-dev`
5. **Set config vars**:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=your-app.herokuapp.com
   ```
6. **Deploy**: `git push heroku main`

## Required Files for Deployment

### 1. Create `Procfile` (for Heroku/Railway)

```procfile
web: gunicorn intellimeal.wsgi:application
```

### 2. Update `requirements.txt` for Production

Add these if not present:
```
gunicorn==21.2.0
whitenoise==6.6.0
```

### 3. Update `settings.py` for Production

Add these settings:

```python
# Static files (for production)
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Security settings for production
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = 'DENY'
```

### 4. Update `ALLOWED_HOSTS`

```python
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1').split(',')
```

## Quick Deployment Checklist

- [ ] Update `settings.py` with production settings
- [ ] Create `Procfile`
- [ ] Update `requirements.txt` with `gunicorn` and `whitenoise`
- [ ] Set `DEBUG=False` in environment variables
- [ ] Generate new `SECRET_KEY` for production
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up static files serving (WhiteNoise)
- [ ] Configure media files storage (S3 or similar)
- [ ] Run migrations on production
- [ ] Create superuser on production

## Environment Variables for Production

```env
SECRET_KEY=your-production-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
DATABASE_URL=postgresql://... (if using PostgreSQL)
USDA_API_KEY=your-key (optional)
NUTRITIONIX_APP_ID=your-id (optional)
NUTRITIONIX_API_KEY=your-key (optional)
```

## Testing Locally Before Deployment

```bash
# Install production dependencies
pip install gunicorn whitenoise

# Collect static files
python manage.py collectstatic

# Test with gunicorn
gunicorn intellimeal.wsgi:application
```

