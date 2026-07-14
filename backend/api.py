from flask import Flask, request, jsonify
from tensorflow.keras.models import load_model
import numpy as np
import cv2
from PIL import Image
from decision_engine import get_decision

app = Flask(__name__)


model = load_model("models/traffic_model.h5")


classes = {
    0: 'Speed limit (20km/h)',
    1: 'Speed limit (30km/h)',
    2: 'Speed limit (50km/h)',
    3: 'Speed limit (60km/h)',
    4: 'Speed limit (70km/h)',
    5: 'Speed limit (80km/h)',
    6: 'End of speed limit (80km/h)',
    7: 'Speed limit (100km/h)',
    8: 'Speed limit (120km/h)',
    9: 'No passing',
    10: 'No passing for vehicles over 3.5 metric tons',
    11: 'Right-of-way at next intersection',
    12: 'Priority road',
    13: 'Yield',
    14: 'Stop',
    15: 'No vehicles',
    16: 'Vehicles over 3.5 metric tons prohibited',
    17: 'No entry',
    18: 'General caution',
    19: 'Dangerous curve to the left',
    20: 'Dangerous curve to the right',
    21: 'Double curve',
    22: 'Bumpy road',
    23: 'Slippery road',
    24: 'Road narrows on the right',
    25: 'Road work',
    26: 'Traffic signals',
    27: 'Pedestrians',
    28: 'Children crossing',
    29: 'Bicycles crossing',
    30: 'Beware of ice/snow',
    31: 'Wild animals crossing',
    32: 'End of all speed and passing limits',
    33: 'Turn right ahead',
    34: 'Turn left ahead',
    35: 'Ahead only',
    36: 'Go straight or right',
    37: 'Go straight or left',
    38: 'Keep right',
    39: 'Keep left',
    40: 'Roundabout mandatory',
    41: 'End of no passing',
    42: 'End of no passing by vehicles over 3.5 metric tons'
}

IMG_SIZE = 30

def preprocess_uploaded_image(image):

    image = image.resize((IMG_SIZE, IMG_SIZE))

    image = np.array(image)

    image = image / 255.0

    image = np.expand_dims(image, axis=0)

    return image

@app.route('/predict', methods=['POST'])
def predict():

    if 'image' not in request.files:
        return jsonify({"error": "No image uploaded"})

    file = request.files['image']

    image = Image.open(file).convert('RGB')

    processed_image = preprocess_uploaded_image(image)

    prediction = model.predict(processed_image)

    predicted_class = np.argmax(prediction)

    confidence = float(np.max(prediction) * 100)

    speed = int(request.form.get("speed", 60))
    weather = request.form.get("weather", "Sunny")

    decision = get_decision(
        classes.get(predicted_class, "Unknown"),
        speed,
        weather
    )

    result = {
        "prediction": classes.get(predicted_class, "Unknown"),
        "confidence": round(confidence, 2),
        "speed": speed,
        "weather": weather,
        "action": decision["action"],
        "recommendation": decision["recommendation"]
    }

    return jsonify(result)




if __name__ == '__main__':
    app.run(debug=True)