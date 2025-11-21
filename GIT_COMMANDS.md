# 🚀 Quick Git Push & Deploy Commands

## Step 1: Git Push to GitHub

### If this is your first time:

```bash
# 1. Initialize git (if not already done)
git init

# 2. Add all files
git add .

# 3. Commit
git commit -m "Initial commit: IntelliMeal MVP"

# 4. Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/IntelliMeal.git

# 5. Push
git branch -M main
git push -u origin main
```

### If you already have a remote:

```bash
git add .
git commit -m "Update: Production ready deployment"
git push origin main
```

## Step 2: Deploy to Live (Choose One)

### Option A: Railway (Easiest - 2 minutes)

1. Go to [railway.app](https://railway.app) and sign up
2. Click "New Project" → "Deploy from GitHub repo"
3. Select your IntelliMeal repository
4. Add these environment variables:
   ```
   SECRET_KEY=your-secret-key-here
   DEBUG=False
   ALLOWED_HOSTS=*.railway.app
   ```
5. Click "Deploy" - Done! 🎉

### Option B: Render (Free Tier)

1. Go to [render.com](https://render.com) and sign up
2. Click "New +" → "Web Service"
3. Connect your GitHub repo
4. Settings:
   - **Build Command**: `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput`
   - **Start Command**: `gunicorn intellimeal.wsgi:application`
5. Add environment variables (same as Railway)
6. Deploy!

## Generate Secret Key

Run this to generate a secure secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the output and use it as your `SECRET_KEY` in production.

## Quick Checklist

- ✅ Code pushed to GitHub
- ✅ Created account on hosting platform
- ✅ Connected GitHub repository
- ✅ Set environment variables (SECRET_KEY, DEBUG, ALLOWED_HOSTS)
- ✅ Deployed!

Your app will be live at: `https://your-app-name.railway.app` (or similar)

