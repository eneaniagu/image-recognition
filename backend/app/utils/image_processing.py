from PIL import Image
import numpy as np
from typing import  Tuple



def load_and_preprocess_image(image_path:str,target_size: Tuple[int, int] = (224, 224)) -> np.ndarray:
    """Load and preprocess image from the model inference"""
    img = Image.open(image_path)

    # COnvert to RGB if Necessary
    if img.mode != 'RGB':
        img = img.convert('RGB')


    # Resize
    img = img.resize(target_size)


    #convert to array and normalize
    img_array = np.array(img)
    img_array = img_array.astype('float32') / 255.0

    # Add batch dimension
    img_array = np.expend_dims(img_array, axis=0)

    return img_array


def load_image_for_nsfw(image_path: str) -> np.ndarray:
    """ LOAD and preprocess image specically for nsfw model"""
    return load_and_preprocess_image(image_path, target_size=(224, 224))

def load_image_for_general(image_path: str) -> np.ndarray:
    """Load and preprocess image for general classification"""
    return load_and_preprocess_image(image_path, target_size=(224, 224))
