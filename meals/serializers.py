from rest_framework import serializers
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from .models import FoodItem, Meal, MealItem, UserGoal, Correction


class FoodItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodItem
        fields = ['id', 'name', 'canonical_label', 'default_portion_g', 
                  'cal_per_100g', 'protein_100g', 'fat_100g', 'carbs_100g', 'source']


class MealItemSerializer(serializers.ModelSerializer):
    food_item = FoodItemSerializer(read_only=True)
    food_item_id = serializers.PrimaryKeyRelatedField(
        queryset=FoodItem.objects.all(),
        source='food_item',
        write_only=True
    )

    class Meta:
        model = MealItem
        fields = ['id', 'food_item', 'food_item_id', 'quantity_g', 'calories']


class MealSerializer(serializers.ModelSerializer):
    predicted_label = FoodItemSerializer(read_only=True)
    predicted_label_id = serializers.PrimaryKeyRelatedField(
        queryset=FoodItem.objects.all(),
        source='predicted_label',
        write_only=True,
        required=False,
        allow_null=True
    )
    items = MealItemSerializer(many=True, read_only=True)
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Meal
        fields = ['id', 'user', 'image', 'predicted_label', 'predicted_label_id',
                  'confidence', 'portion_g', 'calories_estimated', 
                  'created_at', 'items']
        read_only_fields = ['user', 'created_at']


class PredictionResponseSerializer(serializers.Serializer):
    """Serializer for meal upload prediction response"""
    predictions = serializers.ListField(
        child=serializers.DictField(
            child=serializers.CharField()
        )
    )
    estimated_calories = serializers.FloatField(allow_null=True)
    suggested_portion_g = serializers.FloatField(allow_null=True)
    meal_id = serializers.IntegerField(required=False)


class MealConfirmSerializer(serializers.Serializer):
    """Serializer for meal confirmation/correction"""
    food_item_id = serializers.IntegerField()
    portion_g = serializers.FloatField(validators=[MinValueValidator(0)])


class DailySummarySerializer(serializers.Serializer):
    """Serializer for daily summary response"""
    date = serializers.DateField()
    total_calories = serializers.FloatField()
    total_protein = serializers.FloatField()
    total_fat = serializers.FloatField()
    total_carbs = serializers.FloatField()
    meals = MealSerializer(many=True)
    goal_calories = serializers.FloatField(allow_null=True)
    progress_percentage = serializers.FloatField()


class UserGoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserGoal
        fields = ['daily_calorie_goal', 'protein_target_g', 'fat_target_g', 'carbs_target_g']


class CorrectionSerializer(serializers.ModelSerializer):
    corrected_label = FoodItemSerializer(read_only=True)
    corrected_label_id = serializers.PrimaryKeyRelatedField(
        queryset=FoodItem.objects.all(),
        source='corrected_label',
        write_only=True
    )

    class Meta:
        model = Correction
        fields = ['id', 'meal', 'corrected_label', 'corrected_label_id',
                  'corrected_portion_g', 'corrected_by_user', 'created_at']
        read_only_fields = ['corrected_by_user', 'created_at']

