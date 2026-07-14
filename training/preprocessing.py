import cv2
import numpy as np

IMG_SIZE = 30

def preprocess_image(image_path):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError(f"Unable to read image: {image_path}")

    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    image = cv2.resize(
        image,
        (IMG_SIZE, IMG_SIZE),
        interpolation=cv2.INTER_AREA
    )

    image = image.astype(np.float32)

    image /= 255.0

    return image