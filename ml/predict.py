
import joblib
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model location
MODEL_PATH = BASE_DIR / "models" / "crop_model.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)


def prepare_input(N, P, K, temperature, humidity, ph, rainfall):

    return pd.DataFrame([{
        "N": N,
        "P": P,
        "K": K,
        "temperature": temperature,
        "humidity": humidity,
        "ph": ph,
        "rainfall": rainfall
    }])


# Basic crop prediction
def predict_crop(N, P, K, temperature, humidity, ph, rainfall):

    input_data = prepare_input(
        N, P, K, temperature, humidity, ph, rainfall
    )

    prediction = model.predict(input_data)

    return prediction[0]


# Detailed crop prediction
def predict_crop_details(N, P, K, temperature, humidity, ph, rainfall):

    input_data = prepare_input(
        N, P, K, temperature, humidity, ph, rainfall
    )

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    crop_index = list(model.classes_).index(prediction)

    probability = probabilities[crop_index] * 100

    return {
        "recommended_crop": prediction,
        "prediction_probability": round(float(probability), 2)
    }


if __name__ == "__main__":

    result = predict_crop_details(
        N=90,
        P=42,
        K=43,
        temperature=20.87,
        humidity=82.00,
        ph=6.50,
        rainfall=202.93
    )

    print("AgroAI Crop Prediction")
    print("----------------------")
    print("Recommended Crop:", result["recommended_crop"])
    print("Prediction Probability:", result["prediction_probability"], "%")
