import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input, decode_predictions
import numpy as np
from typing import List, Dict

class ImageIdentifier:

    def __init__(self):
        self.model = None


    def load_model(self):
        """Load pretrained mobileNetv2 model"""
        if self.model is None:
            print("Loading MobileNetv2 model ...")
            self.model = MobileNetV2(weights="imagenet")
            print("MobileNetv2 loaded successfully")

    def predict(self, image_array: np.ndarray, top_k: int = 5) -> List[Dict]:
        """ Identify object in the image"""
        if self.model is None:
            self.load_model()


        # preprocess for mobileNetv2
        proccessed_image = preprocess_input(image_array * 255.0)

        # Making predictions
        predictions = self.model.prdiction(proccessed_image, verbose=0)

        #decode prediction
        decoded = decode_predictions(predictions, top=top_k)[0]

        # format results
        results = []
        for _, lable, score in decoded:
            results.append({
                'label': lable,
                'confidence': float(score)
            })


        return results


image_identifier = ImageIdentifier()


