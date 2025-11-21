from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator


class FoodItem(models.Model):
    """Canonical food items with nutrition data"""
    name = models.CharField(max_length=200)
    canonical_label = models.CharField(max_length=200, unique=True)
    default_portion_g = models.FloatField(validators=[MinValueValidator(0)])
    cal_per_100g = models.FloatField(validators=[MinValueValidator(0)])
    protein_100g = models.FloatField(validators=[MinValueValidator(0)], default=0)
    fat_100g = models.FloatField(validators=[MinValueValidator(0)], default=0)
    carbs_100g = models.FloatField(validators=[MinValueValidator(0)], default=0)
    source = models.CharField(max_length=100, default='usda')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Meal(models.Model):
    """User meal logs with predictions"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='meals')
    image = models.ImageField(upload_to='meals/')
    predicted_label = models.ForeignKey(
        FoodItem, 
        null=True, 
        blank=True,
        on_delete=models.SET_NULL,
        related_name='predicted_meals'
    )
    confidence = models.FloatField(default=0.0, validators=[MinValueValidator(0.0)])
    portion_g = models.FloatField(null=True, blank=True, validators=[MinValueValidator(0)])
    calories_estimated = models.FloatField(null=True, blank=True, validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.created_at}"


class MealItem(models.Model):
    """Individual food items in a meal (for multi-item meals)"""
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE, related_name='items')
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE, related_name='meal_items')
    quantity_g = models.FloatField(validators=[MinValueValidator(0)])
    calories = models.FloatField(validators=[MinValueValidator(0)])

    def __str__(self):
        return f"{self.meal} - {self.food_item.name} ({self.quantity_g}g)"


class UserGoal(models.Model):
    """User calorie and macro goals"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='goal')
    daily_calorie_goal = models.FloatField(validators=[MinValueValidator(0)], default=2000)
    protein_target_g = models.FloatField(validators=[MinValueValidator(0)], default=0)
    fat_target_g = models.FloatField(validators=[MinValueValidator(0)], default=0)
    carbs_target_g = models.FloatField(validators=[MinValueValidator(0)], default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.daily_calorie_goal} cal/day"


class Correction(models.Model):
    """User corrections to predictions"""
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE, related_name='corrections')
    corrected_label = models.ForeignKey(
        FoodItem,
        on_delete=models.CASCADE,
        related_name='corrected_meals'
    )
    corrected_portion_g = models.FloatField(validators=[MinValueValidator(0)])
    corrected_by_user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Correction for {self.meal} - {self.corrected_label.name}"

