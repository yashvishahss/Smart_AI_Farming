"""
Crop Disease Detection Model
This module provides disease detection functionality using deep learning
"""

import numpy as np
from PIL import Image
# import tensorflow as tf
# from tensorflow import keras

class DiseaseDetector:
    """
    Disease detection using a pre-trained or custom model
    """
    
    def __init__(self):
        self.diseases = {
            0: {"name": "Healthy", "severity": "None", "color": "#4CAF50"},
            1: {"name": "Leaf Blight", "severity": "Moderate", "color": "#FF9800"},
            2: {"name": "Rust", "severity": "Mild", "color": "#FFC107"},
            3: {"name": "Bacterial Spot", "severity": "Severe", "color": "#F44336"},
            4: {"name": "Powdery Mildew", "severity": "Moderate", "color": "#FF9800"},
            5: {"name": "Leaf Curl", "severity": "Moderate", "color": "#FF5722"},
            6: {"name": "Mosaic Virus", "severity": "Severe", "color": "#E91E63"},
            7: {"name": "Anthracnose", "severity": "Moderate", "color": "#9C27B0"}
        }
        
        self.treatments = {
            "Healthy": {
                "status": "✅ Your crop appears healthy!",
                "maintenance": [
                    "Continue regular monitoring",
                    "Maintain proper irrigation",
                    "Apply preventive measures",
                    "Keep the field clean"
                ]
            },
            "Leaf Blight": {
                "treatment": [
                    "Remove and destroy infected leaves",
                    "Apply copper-based fungicide",
                    "Improve air circulation",
                    "Avoid overhead irrigation"
                ],
                "prevention": [
                    "Use resistant varieties",
                    "Practice crop rotation",
                    "Maintain proper plant spacing",
                    "Remove crop debris"
                ]
            },
            "Rust": {
                "treatment": [
                    "Apply sulfur-based fungicide",
                    "Remove heavily infected leaves",
                    "Increase plant spacing",
                    "Apply early morning irrigation"
                ],
                "prevention": [
                    "Plant resistant varieties",
                    "Avoid dense planting",
                    "Remove volunteer plants",
                    "Monitor regularly"
                ]
            },
            "Bacterial Spot": {
                "treatment": [
                    "Apply copper bactericide",
                    "Remove infected plant parts",
                    "Avoid working with wet plants",
                    "Disinfect tools regularly"
                ],
                "prevention": [
                    "Use disease-free seeds",
                    "Practice crop rotation (3 years)",
                    "Avoid overhead watering",
                    "Maintain good drainage"
                ]
            },
            "Powdery Mildew": {
                "treatment": [
                    "Apply sulfur or potassium bicarbonate",
                    "Improve air circulation",
                    "Remove infected leaves",
                    "Apply neem oil spray"
                ],
                "prevention": [
                    "Plant in full sun",
                    "Avoid overcrowding",
                    "Water at soil level",
                    "Use resistant varieties"
                ]
            },
            "Leaf Curl": {
                "treatment": [
                    "Remove and destroy affected leaves",
                    "Apply systemic insecticide",
                    "Control aphid population",
                    "Improve plant nutrition"
                ],
                "prevention": [
                    "Use virus-free planting material",
                    "Control insect vectors",
                    "Remove infected plants",
                    "Use reflective mulches"
                ]
            },
            "Mosaic Virus": {
                "treatment": [
                    "Remove infected plants immediately",
                    "Control aphid vectors",
                    "No chemical cure available",
                    "Consult agricultural expert"
                ],
                "prevention": [
                    "Use certified disease-free seeds",
                    "Control aphid population",
                    "Remove weeds regularly",
                    "Practice strict sanitation"
                ]
            },
            "Anthracnose": {
                "treatment": [
                    "Apply copper-based fungicide",
                    "Remove infected fruits/leaves",
                    "Improve air circulation",
                    "Reduce humidity"
                ],
                "prevention": [
                    "Use resistant varieties",
                    "Practice crop rotation",
                    "Avoid overhead irrigation",
                    "Maintain proper spacing"
                ]
            }
        }
    
    def preprocess_image(self, image, target_size=(224, 224)):
        """
        Preprocess image for model prediction
        """
        # Resize image
        img = image.resize(target_size)
        
        # Convert to array
        img_array = np.array(img)
        
        # Normalize
        img_array = img_array / 255.0
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array
    
    def analyze_image(self, image):
        """
        Analyze image and detect disease
        For demo purposes, this uses a simple heuristic
        In production, this would use a trained CNN model
        """
        # Preprocess image
        img_array = self.preprocess_image(image)
        
        # Simple heuristic based on color analysis
        # In production, replace this with actual model prediction
        img_rgb = np.array(image.resize((100, 100)))
        
        # Calculate color statistics
        mean_green = np.mean(img_rgb[:, :, 1])
        mean_red = np.mean(img_rgb[:, :, 0])
        std_color = np.std(img_rgb)
        
        # Simple rule-based detection (replace with actual model)
        if mean_green > 120 and std_color < 40:
            # Likely healthy
            disease_id = 0
            confidence = 0.85 + np.random.uniform(-0.05, 0.05)
        elif mean_red > mean_green:
            # Reddish tint - possible rust or blight
            disease_id = np.random.choice([1, 2])
            confidence = 0.75 + np.random.uniform(-0.1, 0.1)
        else:
            # Other diseases
            disease_id = np.random.choice([3, 4, 5, 6, 7])
            confidence = 0.70 + np.random.uniform(-0.1, 0.15)
        
        # Get disease info
        disease_info = self.diseases[disease_id].copy()
        disease_info['confidence'] = min(max(confidence, 0.5), 0.95)
        
        # Generate top predictions
        top_predictions = []
        for i in range(3):
            pred_id = (disease_id + i) % len(self.diseases)
            pred_info = self.diseases[pred_id].copy()
            pred_info['confidence'] = max(0.3, disease_info['confidence'] - i * 0.15)
            top_predictions.append(pred_info)
        
        return disease_info, top_predictions
    
    def get_treatment_info(self, disease_name):
        """
        Get treatment and prevention information for a disease
        """
        return self.treatments.get(disease_name, {})

# Create global instance
detector = DiseaseDetector()
