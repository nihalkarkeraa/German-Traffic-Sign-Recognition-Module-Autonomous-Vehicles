import pandas as pd
import numpy as np
from preprocessing import preprocess_image


def load_dataset(csv_path):

    data = pd.read_csv(csv_path)

    images = []
    labels = []

    for _, row in data.iterrows():

        image_path = "dataset/" + row["Path"]
        label = row["ClassId"]

        try:
            image = preprocess_image(image_path)

            images.append(image)
            labels.append(label)

        except Exception as e:
            print(f"Error loading {image_path}: {e}")

    X = np.array(images, dtype=np.float32)
    y = np.array(labels, dtype=np.int32)

    print(f"Loaded {len(X)} images")
    print(f"Number of classes: {len(np.unique(y))}")

    return X, y