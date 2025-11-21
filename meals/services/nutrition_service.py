"""
Nutrition lookup service using USDA FoodData Central and Nutritionix APIs
"""
import requests
from django.conf import settings
from typing import Dict, Optional, List


class NutritionService:
    """Service for looking up nutrition data from external APIs"""
    
    def __init__(self):
        self.usda_api_key = settings.USDA_API_KEY
        self.nutritionix_app_id = settings.NUTRITIONIX_APP_ID
        self.nutritionix_api_key = settings.NUTRITIONIX_API_KEY
    
    def lookup_food(self, food_name: str) -> Optional[Dict]:
        """
        Lookup nutrition data for a food item
        
        Args:
            food_name: Name of the food item
            
        Returns:
            Dict with nutrition data or None
        """
        # Try USDA first (free, public)
        if self.usda_api_key:
            result = self._lookup_usda(food_name)
            if result:
                return result
        
        # Fallback to Nutritionix
        if self.nutritionix_app_id and self.nutritionix_api_key:
            result = self._lookup_nutritionix(food_name)
            if result:
                return result
        
        # Fallback to default values
        return self._get_default_nutrition(food_name)
    
    def _lookup_usda(self, food_name: str) -> Optional[Dict]:
        """Lookup using USDA FoodData Central API"""
        try:
            # Search for food
            search_url = "https://api.nal.usda.gov/fdc/v1/foods/search"
            params = {
                'api_key': self.usda_api_key,
                'query': food_name,
                'pageSize': 1
            }
            
            response = requests.get(search_url, params=params, timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get('foods') and len(data['foods']) > 0:
                    food = data['foods'][0]
                    
                    # Extract nutrients
                    nutrients = {item['nutrientName']: item['value'] 
                               for item in food.get('foodNutrients', [])}
                    
                    # Map to our format
                    return {
                        'calories': nutrients.get('Energy', 0),
                        'protein': nutrients.get('Protein', 0),
                        'fat': nutrients.get('Total lipid (fat)', 0),
                        'carbs': nutrients.get('Carbohydrate, by difference', 0),
                        'portion_g': 100.0  # USDA data is per 100g
                    }
        except Exception as e:
            print(f"USDA lookup error: {e}")
        
        return None
    
    def _lookup_nutritionix(self, food_name: str) -> Optional[Dict]:
        """Lookup using Nutritionix API"""
        try:
            url = "https://trackapi.nutritionix.com/v2/natural/nutrients"
            headers = {
                'x-app-id': self.nutritionix_app_id,
                'x-app-key': self.nutritionix_api_key,
                'Content-Type': 'application/json'
            }
            data = {
                'query': food_name
            }
            
            response = requests.post(url, json=data, headers=headers, timeout=5)
            if response.status_code == 200:
                result = response.json()
                if result.get('foods') and len(result['foods']) > 0:
                    food = result['foods'][0]
                    
                    return {
                        'calories': food.get('nf_calories', 0),
                        'protein': food.get('nf_protein', 0),
                        'fat': food.get('nf_total_fat', 0),
                        'carbs': food.get('nf_total_carbohydrate', 0),
                        'portion_g': food.get('serving_weight_grams', 100.0)
                    }
        except Exception as e:
            print(f"Nutritionix lookup error: {e}")
        
        return None
    
    def _get_default_nutrition(self, food_name: str) -> Dict:
        """Return default nutrition values when API lookup fails"""
        # Simple defaults based on common food categories
        food_lower = food_name.lower()
        
        defaults = {
            'calories': 200,
            'protein': 10,
            'fat': 5,
            'carbs': 30,
            'portion_g': 100.0
        }
        
        # Category-based defaults
        if 'salad' in food_lower or 'vegetable' in food_lower:
            defaults = {'calories': 50, 'protein': 2, 'fat': 0, 'carbs': 10, 'portion_g': 100.0}
        elif 'meat' in food_lower or 'chicken' in food_lower or 'beef' in food_lower:
            defaults = {'calories': 250, 'protein': 25, 'fat': 15, 'carbs': 0, 'portion_g': 100.0}
        elif 'pizza' in food_lower or 'pasta' in food_lower:
            defaults = {'calories': 300, 'protein': 12, 'fat': 10, 'carbs': 40, 'portion_g': 100.0}
        elif 'cake' in food_lower or 'dessert' in food_lower or 'sweet' in food_lower:
            defaults = {'calories': 400, 'protein': 5, 'fat': 20, 'carbs': 50, 'portion_g': 100.0}
        
        return defaults
    
    def search_food(self, query: str) -> List[Dict]:
        """
        Search for food items
        
        Args:
            query: Search query
            
        Returns:
            List of food item dicts
        """
        results = []
        
        # Try Nutritionix search
        if self.nutritionix_app_id and self.nutritionix_api_key:
            try:
                url = "https://trackapi.nutritionix.com/v2/search/instant"
                headers = {
                    'x-app-id': self.nutritionix_app_id,
                    'x-app-key': self.nutritionix_api_key
                }
                params = {'query': query}
                
                response = requests.get(url, headers=headers, params=params, timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    for item in data.get('common', [])[:10]:
                        results.append({
                            'name': item.get('food_name', ''),
                            'canonical_label': item.get('tag_name', ''),
                        })
            except Exception as e:
                print(f"Nutritionix search error: {e}")
        
        return results

