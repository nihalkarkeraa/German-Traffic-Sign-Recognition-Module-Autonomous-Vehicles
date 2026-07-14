from dataset_loader import load_dataset
from model_builder import build_model
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

# Load Dataset
print("Loading dataset...")

X, y = load_dataset("dataset/Train.csv")

print(f"Total Images: {len(X)}")
print(f"Total Classes: {len(set(y))}")

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print(f"Training Samples: {len(X_train)}")
print(f"Testing Samples: {len(X_test)}")

# Number of Classes
num_classes = len(set(y))

# Build Model
model = build_model(num_classes)

print("\nModel Summary:")
model.summary()

# Train Model
history = model.fit(
    X_train,
    y_train,
    epochs=50,
    validation_data=(X_test, y_test),
    batch_size=32
)

# Evaluate Model
loss, accuracy = model.evaluate(X_test, y_test)

print("\n========================")
print(f"Test Accuracy: {accuracy*100:.2f}%")
print(f"Test Loss: {loss:.4f}")
print("========================")

# Save Model
model.save("models/traffic_model.h5")

print("\nModel saved successfully!")

# --------------------------
# Accuracy Graph
# --------------------------

plt.figure(figsize=(8,5))

plt.plot(history.history['accuracy'], label='Training Accuracy')
plt.plot(history.history['val_accuracy'], label='Validation Accuracy')

plt.title("Model Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")

plt.legend()

plt.savefig("models/accuracy_plot.png")

# --------------------------
# Loss Graph
# --------------------------

plt.figure(figsize=(8,5))

plt.plot(history.history['loss'], label='Training Loss')
plt.plot(history.history['val_loss'], label='Validation Loss')

plt.title("Model Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")

plt.legend()

plt.savefig("models/loss_plot.png")

print("Training graphs saved.")