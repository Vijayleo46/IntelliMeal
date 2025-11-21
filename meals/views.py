from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.shortcuts import render
from django.db.models import Q
from django.utils import timezone
from datetime import datetime, date
from .models import Meal, FoodItem, MealItem, Correction
from .serializers import (
    MealSerializer, FoodItemSerializer, PredictionResponseSerializer,
    MealConfirmSerializer, DailySummarySerializer
)
from .services.ml_service import MLService
from .services.nutrition_service import NutritionService


ml_service = MLService()
nutrition_service = NutritionService()


def index(request):
    """Serve the main frontend page"""
    return render(request, 'meals/index.html')


@api_view(['POST'])
@permission_classes([AllowAny])  # Allow unauthenticated for MVP
def upload_meal(request):
    """Upload meal image and get predictions"""
    if 'image' not in request.FILES:
        return Response(
            {'error': 'No image file provided'}, 
            status=status.HTTP_400_BAD_REQUEST
        )

    image_file = request.FILES['image']
    
    # Validate image
    if not image_file.content_type.startswith('image/'):
        return Response(
            {'error': 'File must be an image'}, 
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        # Get predictions from ML service
        predictions = ml_service.predict(image_file)
        
        # Get top prediction
        top_prediction = predictions[0] if predictions else None
        
        # Lookup nutrition data
        estimated_calories = None
        suggested_portion_g = None
        food_item = None
        
        if top_prediction:
            label = top_prediction['label']
            confidence = top_prediction['confidence']
            
            # Try to find or create food item
            food_item, created = FoodItem.objects.get_or_create(
                canonical_label=label.lower(),
                defaults={
                    'name': label,
                    'default_portion_g': 100.0,
                    'cal_per_100g': 0.0,
                }
            )
            
            # If new or missing nutrition data, fetch from API
            if created or food_item.cal_per_100g == 0:
                nutrition_data = nutrition_service.lookup_food(label)
                if nutrition_data:
                    food_item.cal_per_100g = nutrition_data.get('calories', 0)
                    food_item.protein_100g = nutrition_data.get('protein', 0)
                    food_item.fat_100g = nutrition_data.get('fat', 0)
                    food_item.carbs_100g = nutrition_data.get('carbs', 0)
                    food_item.default_portion_g = nutrition_data.get('portion_g', 100)
                    food_item.save()
            
            # Estimate calories for default portion
            if food_item.cal_per_100g > 0:
                suggested_portion_g = food_item.default_portion_g
                estimated_calories = (food_item.cal_per_100g / 100.0) * suggested_portion_g
        
        # Get or create a demo user for unauthenticated requests
        from django.contrib.auth.models import User
        if request.user.is_authenticated:
            user = request.user
        else:
            user, _ = User.objects.get_or_create(
                username='demo_user',
                defaults={'email': 'demo@intellimeal.com'}
            )
        
        # Create meal record
        meal = Meal.objects.create(
            user=user,
            image=image_file,
            predicted_label=food_item,
            confidence=top_prediction['confidence'] if top_prediction else 0.0,
            portion_g=suggested_portion_g,
            calories_estimated=estimated_calories
        )
        
        # Format predictions for response
        predictions_list = [
            {
                'label': p['label'],
                'confidence': round(p['confidence'], 3)
            }
            for p in predictions[:3]  # Top 3
        ]
        
        response_data = {
            'predictions': predictions_list,
            'estimated_calories': round(estimated_calories, 1) if estimated_calories else None,
            'suggested_portion_g': round(suggested_portion_g, 1) if suggested_portion_g else None,
            'meal_id': meal.id
        }
        
        serializer = PredictionResponseSerializer(response_data)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response(
            {'error': str(e)}, 
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
@permission_classes([AllowAny])  # Allow unauthenticated for MVP
def confirm_meal(request, meal_id):
    """Confirm or correct meal prediction"""
    # Get or create a demo user for unauthenticated requests
    from django.contrib.auth.models import User
    if request.user.is_authenticated:
        user = request.user
    else:
        user, _ = User.objects.get_or_create(
            username='demo_user',
            defaults={'email': 'demo@intellimeal.com'}
        )
    
    try:
        meal = Meal.objects.get(id=meal_id, user=user)
    except Meal.DoesNotExist:
        return Response(
            {'error': 'Meal not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
    
    serializer = MealConfirmSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    food_item_id = serializer.validated_data['food_item_id']
    portion_g = serializer.validated_data['portion_g']
    
    try:
        food_item = FoodItem.objects.get(id=food_item_id)
    except FoodItem.DoesNotExist:
        return Response(
            {'error': 'Food item not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
    
    # Store original prediction for comparison
    original_label_id = meal.predicted_label_id if meal.predicted_label else None
    
    # Update meal
    meal.predicted_label = food_item
    meal.portion_g = portion_g
    meal.calories_estimated = (food_item.cal_per_100g / 100.0) * portion_g
    meal.save()
    
    # Create correction record if different from original prediction
    if original_label_id != food_item_id:
        Correction.objects.create(
            meal=meal,
            corrected_label=food_item,
            corrected_portion_g=portion_g,
            corrected_by_user=user
        )
    
    # Create or update meal item
    MealItem.objects.update_or_create(
        meal=meal,
        defaults={
            'food_item': food_item,
            'quantity_g': portion_g,
            'calories': meal.calories_estimated
        }
    )
    
    return Response(MealSerializer(meal).data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])  # Allow unauthenticated for MVP
def daily_summary(request):
    """Get daily meal summary and totals"""
    date_str = request.query_params.get('date', None)
    
    if date_str:
        try:
            target_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            return Response(
                {'error': 'Invalid date format. Use YYYY-MM-DD'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
    else:
        target_date = timezone.now().date()
    
    # Get or create a demo user for unauthenticated requests
    from django.contrib.auth.models import User
    if request.user.is_authenticated:
        user = request.user
    else:
        user, _ = User.objects.get_or_create(
            username='demo_user',
            defaults={'email': 'demo@intellimeal.com'}
        )
    
    # Get meals for the day
    meals = Meal.objects.filter(
        user=user,
        created_at__date=target_date
    ).prefetch_related('items', 'items__food_item')
    
    # Calculate totals from meal items
    meal_items = MealItem.objects.filter(
        meal__user=user,
        meal__created_at__date=target_date
    ).select_related('food_item')
    
    # Calculate totals properly
    total_calories = 0
    total_protein = 0
    total_fat = 0
    total_carbs = 0
    
    for item in meal_items:
        total_calories += item.calories or 0
        # Calculate macros based on quantity
        quantity_factor = item.quantity_g / 100.0
        total_protein += (item.food_item.protein_100g or 0) * quantity_factor
        total_fat += (item.food_item.fat_100g or 0) * quantity_factor
        total_carbs += (item.food_item.carbs_100g or 0) * quantity_factor
    
    # Fallback to meal-level estimates if no meal items
    if total_calories == 0:
        total_calories = sum(m.calories_estimated or 0 for m in meals)
        # For meals without items, we can't calculate macros accurately
        # but we can try from predicted_label if available
        for meal in meals:
            if meal.predicted_label and meal.portion_g:
                factor = meal.portion_g / 100.0
                total_protein += (meal.predicted_label.protein_100g or 0) * factor
                total_fat += (meal.predicted_label.fat_100g or 0) * factor
                total_carbs += (meal.predicted_label.carbs_100g or 0) * factor
    
    totals = {
        'total_calories': total_calories,
        'total_protein': total_protein,
        'total_fat': total_fat,
        'total_carbs': total_carbs,
    }
    
    # Get user goal
    goal_calories = None
    try:
        goal = user.goal
        goal_calories = goal.daily_calorie_goal
    except:
        pass
    
    progress_percentage = 0
    if goal_calories and totals['total_calories']:
        progress_percentage = min(100, (totals['total_calories'] / goal_calories) * 100)
    
    response_data = {
        'date': target_date.isoformat(),
        'total_calories': round(totals['total_calories'], 1),
        'total_protein': round(totals['total_protein'], 1),
        'total_fat': round(totals['total_fat'], 1),
        'total_carbs': round(totals['total_carbs'], 1),
        'meals': MealSerializer(meals, many=True).data,
        'goal_calories': goal_calories,
        'progress_percentage': round(progress_percentage, 1)
    }
    
    serializer = DailySummarySerializer(response_data)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])  # Allow unauthenticated for MVP
def search_food(request):
    """Search for food items"""
    query = request.query_params.get('q', '').strip()
    
    if not query:
        return Response(
            {'error': 'Query parameter "q" is required'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Search local database
    foods = FoodItem.objects.filter(
        Q(name__icontains=query) | Q(canonical_label__icontains=query)
    )[:20]
    
    if foods.exists():
        serializer = FoodItemSerializer(foods, many=True)
        return Response(serializer.data)
    
    # Fallback to external API
    try:
        results = nutrition_service.search_food(query)
        return Response(results)
    except Exception as e:
        return Response(
            {'error': f'Search failed: {str(e)}'}, 
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

