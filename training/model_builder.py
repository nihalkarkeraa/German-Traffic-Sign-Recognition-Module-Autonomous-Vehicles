from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D
from tensorflow.keras.layers import MaxPooling2D
from tensorflow.keras.layers import Flatten
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Dropout


def build_model(num_classes):

    model = Sequential()

    # First Convolution Block
    model.add(
        Conv2D(
            32,
            (3, 3),
            activation='relu',
            input_shape=(30, 30, 3)
        )
    )

    model.add(
        MaxPooling2D(
            pool_size=(2, 2)
        )
    )

    # Second Convolution Block
    model.add(
        Conv2D(
            64,
            (3, 3),
            activation='relu'
        )
    )

    model.add(
        MaxPooling2D(
            pool_size=(2, 2)
        )
    )

    # Flatten
    model.add(Flatten())

    # Dense Layer
    model.add(
        Dense(
            128,
            activation='relu'
        )
    )

    # Dropout
    model.add(
        Dropout(
            0.5
        )
    )

    # Output Layer
    model.add(
        Dense(
            num_classes,
            activation='softmax'
        )
    )

    # Compile Model
    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )

    return model