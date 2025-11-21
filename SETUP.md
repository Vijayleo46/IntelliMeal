# Quick Setup Guide

## 1. Install Python Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## 2. Configure Environment

Copy `.env.example` to `.env` and update with your settings:

```bash
# Windows:
copy .env.example .env

# Linux/Mac:
cp .env.example .env
```

Edit `.env` and add your API keys (optional for MVP).

## 3. Initialize Database

```bash
python manage.py makemigrations
python manage.py migrate
```

## 4. Create Admin User (Optional)

```bash
python manage.py createsuperuser
```

## 5. Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## 6. (Optional) Train ML Model

The app works with mock predictions by default. To train the actual model:

```bash
python ml_service/train_model.py
```

**Note**: This will download the Food-101 dataset (~5GB) and may take several hours to train.

## Testing the App

1. Go to `http://localhost:8000`
2. Upload a food image or take a photo
3. Click "Analyze Food" to get predictions
4. View your daily summary on the dashboard

## Troubleshooting

### TensorFlow Installation Issues

If TensorFlow fails to install, try:
```bash
pip install tensorflow-cpu  # For CPU-only systems
```

### API Key Setup

- **USDA FoodData Central**: Free API key at https://fdc.nal.usda.gov/api-guide.html
- **Nutritionix**: Sign up at https://www.nutritionix.com/business/api

The app works without API keys using default nutrition values.

### Database Issues

If using PostgreSQL, update `settings.py` to use PostgreSQL instead of SQLite and run migrations again.

