import pandas as pd
from pathlib import Path

# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
data_path = BASE_DIR / "data" / "Crop_recommendation.csv"

df = pd.read_csv(data_path)

# Display dataset information
print("\n--- Dataset Shape ---")
print(df.shape)

print("\n--- First 5 Records ---")
print(df.head())

print("\n--- Dataset Information ---")
print(df.info())

print("\n--- Statistical Summary ---")
print(df.describe())

print("\n--- Crop Distribution ---")
print(df["label"].value_counts()) 

# Check duplicate records
print("\n--- Duplicate Records ---")
print(df.duplicated().sum())

import matplotlib.pyplot as plt
import seaborn as sns

# Crop distribution visualization
plt.figure(figsize=(12, 6))

sns.countplot(
    data=df,
    x="label",
    order=df["label"].value_counts().index
)

plt.title("Crop Distribution in AgroAI Dataset")
plt.xlabel("Crop")
plt.ylabel("Number of Samples")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Feature correlation heatmap

plt.figure(figsize=(10, 7))

correlation = df.drop(columns=["label"]).corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.show()

# Separate features and target

X = df.drop("label", axis=1)
y = df["label"]

print("\n--- Features (X) ---")
print(X.head())

print("\n--- Target (y) ---")
print(y.head())

print("\nFeatures shape:", X.shape)
print("Target shape:", y.shape)

from sklearn.model_selection import train_test_split

# Split dataset into training and testing sets

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\n--- Training and Testing Data ---")
print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)

