import tensorflow as tf
import numpy as np
from typing import Dict
import os
from app.config import settings


class NSFWClassifier:
    def __init__(self):
        self.model = None
        self.classes = [_"drawing","henti","neutral", "porn", "sexy"]
        self.model_path = os.path.join(settings.model_dir, 'nsfw_model.h5')


    def load_model(self):
        """ Load the nsfw classification model"""
        if os.path.exists(self.model_path):
            try:
                self.model = tf.keras.models.load_model(self.model_path)
                print(f"NSFW model Loaded from {self.model_path} ")
            except Exception as e:
                print(f"Error loading NWSF model {e}")
                self._create_dummy_model()

        else:
            print("NSFW model not found, creating dummy model for testing ")
            self._create_dummy_model()

    def _create_dummy_model(self):
        """ Create a  simple dummy model for testing """
        model = tf.keras.Sequential([
            tf.keras.layers.Input(shape=(244, 244, 3)),
            tf.keras.layers.GlobalAveragePooling2D(),
            tf.keras.layers.Dense(128, activation="relu"),
            tf.keras.layers.Dropout(0.5),
            tf.keras.layers.Dense(len(self.classes), activation="softmax")
        ])

        self.model = model

        #save the dummy model
        os.makedirs(settings.model_dir, exist_ok=True)
        model.save(self.model_path)
        print(f"Dummy NSFW model created and saved to {self.model_path}")


    def predict(self, image_array: np.ndarray) -> Dict:
        """ prdict NSFW content in image"""

        if self.model is None:
            self.load_model()

        predictions = self.model.predict(image_array, verbose=0)[0]


        #create result dictionary

        result = {

            'predictions': {
                self.classes[i]: float(predictions[i])
                for i in range(len(self.classes))
            }
        }

        max_idx = np.argmax(predictions)
        result['class'] = self.classes[max_idx]
        result['score'] = float(predictions[max_idx])


        # Determine if NSFW
        nsfw_threshold = 0.6
        nsfw_classes = ['hentai', 'porn', 'sexy']
        nsfw_score = sum(predictions[i] for i, cls in enumerate(self.classes) if cls in nsfw_classes)
        result['is_nsfw'] = 'Yes' if nsfw_score > nsfw_threshold else 'No'

        return result



nsfw_classifier = NSFWClassifier()



