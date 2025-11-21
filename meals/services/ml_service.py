"""
ML Service for food classification
"""
import os
import numpy as np
from PIL import Image
from django.conf import settings
import io

try:
    import tensorflow as tf
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False
    print("TensorFlow not available. Using mock predictions.")


class MLService:
    """Service for ML model inference"""
    
    def __init__(self):
        self.model = None
        self.img_size = settings.ML_MODEL_IMG_SIZE
        self.model_path = settings.ML_MODEL_PATH
        self._load_model()
    
    def _load_model(self):
        """Load the trained model"""
        # For MVP, we'll use a placeholder that returns mock predictions
        # In production, load the actual trained model
        if not TF_AVAILABLE:
            self.model = None
            return
            
        if os.path.exists(self.model_path):
            try:
                self.model = tf.keras.models.load_model(self.model_path)
                print(f"Loaded model from {self.model_path}")
            except Exception as e:
                print(f"Error loading model: {e}. Using mock predictions.")
                self.model = None
        else:
            print(f"Model not found at {self.model_path}. Using mock predictions.")
            self.model = None
    
    def _preprocess_image(self, image_file):
        """Preprocess image for model input"""
        # Read image
        image = Image.open(image_file)
        
        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        # Resize
        image = image.resize((self.img_size, self.img_size))
        
        # Convert to array and normalize
        img_array = np.array(image) / 255.0
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array
    
    def _get_food101_labels(self):
        """Get Food-101 class labels"""
        # Food-101 classes (subset for MVP)
        return [
            'apple_pie', 'baby_back_ribs', 'baklava', 'beef_carpaccio', 'beef_tartare',
            'beet_salad', 'beignets', 'bibimbap', 'bread_pudding', 'breakfast_burrito',
            'bruschetta', 'caesar_salad', 'cannoli', 'caprese_salad', 'carrot_cake',
            'ceviche', 'cheesecake', 'cheese_plate', 'chicken_curry', 'chicken_quesadilla',
            'chicken_wings', 'chocolate_cake', 'chocolate_mousse', 'churros', 'clam_chowder',
            'club_sandwich', 'crab_cakes', 'creme_brulee', 'croque_madame', 'cup_cakes',
            'deviled_eggs', 'donuts', 'dumplings', 'eggs_benedict', 'escargots',
            'falafel', 'filet_mignon', 'fish_and_chips', 'foie_gras', 'french_fries',
            'french_onion_soup', 'french_toast', 'fried_calamari', 'fried_rice', 'frozen_yogurt',
            'garlic_bread', 'gnocchi', 'greek_salad', 'grilled_cheese_sandwich', 'grilled_salmon',
            'guacamole', 'gyoza', 'hamburger', 'hot_and_sour_soup', 'hot_dog',
            'huevos_rancheros', 'hummus', 'ice_cream', 'lasagna', 'lobster_bisque',
            'lobster_roll_sandwich', 'macaroni_and_cheese', 'macarons', 'miso_soup', 'mussels',
            'nachos', 'omelette', 'onion_rings', 'oysters', 'pad_thai',
            'paella', 'pancakes', 'panna_cotta', 'peking_duck', 'pho',
            'pizza', 'pork_chop', 'poutine', 'prime_rib', 'pulled_pork_sandwich',
            'ramen', 'ravioli', 'red_velvet_cake', 'risotto', 'samosa',
            'sashimi', 'scallops', 'seaweed_salad', 'shrimp_and_grits', 'spaghetti_bolognese',
            'spaghetti_carbonara', 'spring_rolls', 'steak', 'strawberry_shortcake', 'sushi',
            'tacos', 'takoyaki', 'tiramisu', 'tuna_tartare', 'waffles'
        ]
    
    def _mock_predict(self, image_file):
        """Mock predictions for MVP when model is not available"""
        # Return mock predictions based on common foods
        labels = self._get_food101_labels()
        
        # Simple mock: return random top 3 predictions
        np.random.seed(hash(str(image_file.name)) % 2**32)
        top_indices = np.random.choice(len(labels), 3, replace=False)
        
        predictions = []
        confidence_base = 0.7
        for idx in top_indices:
            confidence = confidence_base - (len(predictions) * 0.15)
            predictions.append({
                'label': labels[idx].replace('_', ' ').title(),
                'confidence': max(0.1, confidence)
            })
        
        return predictions
    
    def predict(self, image_file):
        """
        Predict food class from image
        
        Args:
            image_file: Django UploadedFile or file-like object
            
        Returns:
            List of dicts with 'label' and 'confidence' keys, sorted by confidence
        """
        try:
            # If model is not loaded or TF not available, use mock predictions
            if self.model is None or not TF_AVAILABLE:
                return self._mock_predict(image_file)
            
            # Preprocess image
            img_array = self._preprocess_image(image_file)
            
            # Get predictions
            predictions = self.model.predict(img_array, verbose=0)[0]
            
            # Get top predictions
            top_indices = np.argsort(predictions)[::-1][:3]
            labels = self._get_food101_labels()
            
            results = []
            for idx in top_indices:
                results.append({
                    'label': labels[idx].replace('_', ' ').title(),
                    'confidence': float(predictions[idx])
                })
            
            return results
            
        except Exception as e:
            print(f"Prediction error: {e}")
            # Fallback to mock predictions
            return self._mock_predict(image_file)

