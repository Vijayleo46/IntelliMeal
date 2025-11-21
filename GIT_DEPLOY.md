# 📤 Git Push & Deploy Guide

## Quick Git Commands

### 1. Initialize Git (First Time Only)

```bash
git init
```

### 2. Add All Files

```bash
git add .
```

### 3. Commit Changes

```bash
git commit -m "Initial commit: IntelliMeal MVP with Bootstrap"
```

### 4. Add Remote Repository

**If you already have a GitHub repository:**

```bash
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/IntelliMeal.git
```

**Or create a new repository on GitHub first:**
1. Go to [github.com](https://github.com)
2. Click "New repository"
3. Name it "IntelliMeal"
4. Don't initialize with README (we already have one)
5. Copy the repository URL
6. Use the command above with your URL

### 5. Push to GitHub

```bash
# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

## Complete Workflow Example

```bash
# 1. Check status
git status

# 2. Add files
git add .

# 3. Commit
git commit -m "Your commit message"

# 4. Push
git push origin main
```

## For Future Updates

After making changes:

```bash
git add .
git commit -m "Description of changes"
git push origin main
```

## Deploy to Live (Choose One Platform)

### 🚂 Railway (Easiest - Recommended)

1. **Push to GitHub** (steps above)
2. **Go to** [railway.app](https://railway.app)
3. **Click** "New Project" → "Deploy from GitHub repo"
4. **Select** your IntelliMeal repository
5. **Add environment variables**:
   - `SECRET_KEY` = (generate new one)
   - `DEBUG` = `False`
   - `ALLOWED_HOSTS` = `your-app.railway.app`
6. **Deploy** - Railway auto-detects Django and deploys!

### 🌐 Render (Free Tier)

1. **Push to GitHub** (steps above)
2. **Go to** [render.com](https://render.com)
3. **Click** "New +" → "Web Service"
4. **Connect** your GitHub repository
5. **Configure**:
   - **Build Command**: `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput`
   - **Start Command**: `gunicorn intellimeal.wsgi:application`
6. **Add environment variables** (same as Railway)
7. **Deploy** - Auto-deploys on every git push!

### 🐍 PythonAnywhere (Free Tier)

1. **Push to GitHub** (steps above)
2. **Sign up** at [pythonanywhere.com](https://www.pythonanywhere.com)
3. **Open Bash console**
4. **Clone your repo**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/IntelliMeal.git
   ```
5. **Create Web App** in dashboard
6. **Configure WSGI file** to point to your app
7. **Set environment variables** in Web tab
8. **Reload** the app

## Environment Variables for Production

Set these in your hosting platform:

```env
SECRET_KEY=your-very-long-random-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-app.railway.app,your-domain.com
```

**Generate a new SECRET_KEY:**
```python
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Important Notes

✅ **Before deploying:**
- Update `ALLOWED_HOSTS` in settings
- Set `DEBUG=False` in production
- Generate new `SECRET_KEY` for production
- Test locally with `gunicorn` first

✅ **Files already configured:**
- ✅ `Procfile` - for Heroku/Railway
- ✅ `requirements.txt` - includes gunicorn & whitenoise
- ✅ `settings.py` - production-ready settings
- ✅ `.gitignore` - excludes sensitive files

## Troubleshooting

**If push is rejected:**
```bash
git pull origin main --rebase
git push origin main
```

**If you need to force push (be careful!):**
```bash
git push origin main --force
```

**Check remote URL:**
```bash
git remote -v
```

**Change remote URL:**
```bash
git remote set-url origin NEW_URL
```

