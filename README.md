# IntelliMeal - AI-Powered Food Recognition & Calorie Tracker

An MVP web application that uses machine learning to recognize food from photos and estimate calories and nutrients.

## Features

- 📸 **Image Upload**: Upload food photos or take pictures with your camera
- 🤖 **AI Food Recognition**: Uses transfer learning (MobileNetV2) trained on Food-101 dataset
- 📊 **Nutrition Lookup**: Integrates with USDA FoodData Central and Nutritionix APIs
- 📈 **Daily Dashboard**: Track calories, macros, and meal history
- ✏️ **Correction System**: Users can correct predictions to improve accuracy
- 🎯 **Goal Tracking**: Set daily calorie goals and track progress

## Tech Stack

- **Backend**: Django 4.2 + Django REST Framework
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **ML**: TensorFlow 2.15 (MobileNetV2 transfer learning)
- **Database**: SQLite (default) or PostgreSQL
- **APIs**: USDA FoodData Central, Nutritionix

## Setup Instructions

### 1. Install Dependencies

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

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
USDA_API_KEY=your-usda-api-key  # Optional
NUTRITIONIX_APP_ID=your-app-id  # Optional
NUTRITIONIX_API_KEY=your-api-key  # Optional
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser

```bash
python manage.py createsuperuser
```

### 5. (Optional) Train ML Model

The app works with mock predictions by default. To train the actual model:

```bash
python ml_service/train_model.py
```

This will download the Food-101 dataset (requires internet) and train the model. The process may take several hours depending on your hardware.

### 6. Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## API Endpoints

- `POST /api/meal/upload/` - Upload food image and get predictions
- `POST /api/meal/<id>/confirm/` - Confirm or correct meal prediction
- `GET /api/user/daily-summary/?date=YYYY-MM-DD` - Get daily meal summary
- `GET /api/food/search/?q=query` - Search for food items

## Project Structure

```
IntelliMeal/
├── intellimeal/          # Django project settings
├── meals/                # Main app
│   ├── models.py         # Database models
│   ├── views.py          # API views
│   ├── serializers.py    # DRF serializers
│   ├── services/         # Business logic
│   │   ├── ml_service.py      # ML inference
│   │   └── nutrition_service.py  # Nutrition API integration
│   └── urls.py
├── users/                # User management app
├── ml_service/           # ML training scripts
├── templates/            # HTML templates
├── static/               # Static files
└── media/                # Uploaded images
```

## Database Schema

- **FoodItem**: Canonical food items with nutrition data
- **Meal**: User meal logs with predictions
- **MealItem**: Individual food items in a meal
- **UserGoal**: User calorie and macro goals
- **Correction**: User corrections to predictions

## ML Model Training

The model uses transfer learning with MobileNetV2:
- Base: MobileNetV2 (ImageNet weights)
- Dataset: Food-101 (101 classes, 101k images)
- Output: 101-class food classification
- Training: 5 epochs with early stopping

## External APIs

### USDA FoodData Central
- Free, public API
- Requires API key: https://fdc.nal.usda.gov/api-guide.html
- Good for standard nutrition data

### Nutritionix
- Commercial API with rich restaurant/branded database
- Requires signup: https://www.nutritionix.com/business/api
- Better for real-world food items

## Future Enhancements

- [ ] Portion estimation using semantic segmentation
- [ ] Recipe and ingredient refinement
- [ ] Mobile app with TensorFlow Lite
- [ ] Meal plan generator with healthier swaps
- [ ] Weekly summaries and trends
- [ ] Gamification (streaks, badges)
- [ ] User personalization based on corrections

## Privacy & Safety

- Images are stored securely on the server
- Users can delete their images and logs
- Calorie estimates are approximate - always show confidence scores
- Allow user corrections to improve accuracy

## License

MIT License

## Contributing

Contributions welcome! Please open an issue or submit a pull request.

