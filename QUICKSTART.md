# 🚀 Quick Start Guide - How to Run IntelliMeal

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Step-by-Step Instructions

### Step 1: Open Terminal/Command Prompt
Open PowerShell or Command Prompt in the project directory:
```powershell
cd C:\Users\vijay\IntelliMeal
```

### Step 2: Create Virtual Environment
```powershell
python -m venv venv
```

### Step 3: Activate Virtual Environment
```powershell
# Windows PowerShell:
venv\Scripts\Activate.ps1

# If you get an execution policy error, run this first:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# OR use Command Prompt (cmd):
venv\Scripts\activate.bat
```

### Step 4: Install Dependencies
```powershell
pip install -r requirements.txt
```

**Note**: If TensorFlow installation fails, you can skip it for now (the app works with mock predictions):
```powershell
pip install -r requirements.txt --ignore-installed tensorflow
```

### Step 5: Create Environment File (Optional)
Create a `.env` file in the project root (or copy from `env.example`):
```powershell
# Windows PowerShell:
Copy-Item env.example .env

# OR manually create .env file with:
# SECRET_KEY=your-secret-key-here
# DEBUG=True
```

### Step 6: Run Database Migrations
```powershell
python manage.py makemigrations
python manage.py migrate
```

### Step 7: (Optional) Create Admin User
```powershell
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### Step 8: Run the Development Server
```powershell
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Step 9: Open in Browser
Open your browser and go to:
```
http://localhost:8000
```
or
```
http://127.0.0.1:8000
```

## 🎉 You're Ready!

The app is now running! You can:
1. Upload a food image
2. Get AI predictions
3. View your daily nutrition summary

## Common Issues & Solutions

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution**: Make sure your virtual environment is activated and dependencies are installed:
```powershell
venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: "Port 8000 already in use"
**Solution**: Use a different port:
```powershell
python manage.py runserver 8001
```

### Issue: "Execution Policy" error in PowerShell
**Solution**: Run this command:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: TensorFlow installation fails
**Solution**: The app works without TensorFlow using mock predictions. You can:
- Skip TensorFlow: `pip install -r requirements.txt --ignore-installed tensorflow`
- Or install CPU-only version: `pip install tensorflow-cpu`

## Accessing Admin Panel

If you created a superuser, access the admin panel at:
```
http://localhost:8000/admin
```

## Stopping the Server

Press `CTRL + C` in the terminal to stop the development server.

## Next Steps

- **Train ML Model** (optional): `python ml_service/train_model.py`
- **Add API Keys**: Update `.env` file with USDA/Nutritionix API keys for better nutrition data
- **Customize**: Modify settings, add features, or improve the UI

