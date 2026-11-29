
import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
df = pd.read_csv(BASE_DIR / "data" / "Crop_recommendation.csv")

# Separate features and target
X = df.drop("label", axis=1)
y = df["label"]

# Recreate the same train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Load saved model
model = joblib.load(BASE_DIR / "models" / "crop_model.pkl")

# Select 10 unseen test records
X_sample = X_test.head(10)
y_actual = y_test.head(10)

# Make predictions
y_predicted = model.predict(X_sample)

# Display results
print("\nAgroAI - Crop Prediction Testing")
print("--------------------------------")

for actual, predicted in zip(y_actual, y_predicted):
    print(f"Actual: {actual:<15} Predicted: {predicted}")

# Calculate sample accuracy
accuracy = accuracy_score(y_actual, y_predicted)

print("\nAccuracy on these 10 records:", accuracy * 100, "%")
