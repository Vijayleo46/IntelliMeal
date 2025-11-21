from django.contrib import admin
from .models import FoodItem, Meal, MealItem, UserGoal, Correction


@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ['name', 'canonical_label', 'cal_per_100g', 'source']
    search_fields = ['name', 'canonical_label']


@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):
    list_display = ['user', 'predicted_label', 'calories_estimated', 'created_at']
    list_filter = ['created_at', 'user']
    search_fields = ['user__username']


@admin.register(MealItem)
class MealItemAdmin(admin.ModelAdmin):
    list_display = ['meal', 'food_item', 'quantity_g', 'calories']


@admin.register(UserGoal)
class UserGoalAdmin(admin.ModelAdmin):
    list_display = ['user', 'daily_calorie_goal', 'created_at']


@admin.register(Correction)
class CorrectionAdmin(admin.ModelAdmin):
    list_display = ['meal', 'corrected_label', 'corrected_portion_g', 'created_at']

