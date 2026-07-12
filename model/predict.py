"""
predict.py
----------
Dipanggil dari sistem web PHP untuk memprediksi risiko diabetes seorang
pasien berdasarkan 4 fitur yang dipilih RFE pada paper acuan:
Glucose, BloodPressure, Insulin, BMI.

Pemakaian dari command line (4 argumen berurutan):
    python predict.py <glucose> <blood_pressure> <insulin> <bmi>

Output: JSON satu baris, contoh:
    {"label": "Diabetic", "confidence": 0.8342}
"""

import sys
import json
import numpy as np
import joblib
from tensorflow.keras.models import load_model

import os

# Path dihitung berdasarkan lokasi file predict.py ini sendiri, supaya tetap
# benar walaupun script dipanggil dari working directory lain (misalnya saat
# dipanggil PHP lewat shell_exec, working directory-nya adalah folder web/).
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(SCRIPT_DIR, "diabetes_model.h5")
SCALER_PATH = os.path.join(SCRIPT_DIR, "scaler.save")
FEATURES_PATH = os.path.join(SCRIPT_DIR, "selected_features.json")
TIME_STEPS = 8


def predict(glucose, blood_pressure, insulin, bmi):
    with open(FEATURES_PATH) as f:
        selected_features = json.load(f)  # urutan harus sama dg saat training

    scaler = joblib.load(SCALER_PATH)
    model = load_model(MODEL_PATH)

    # Susun input sesuai urutan fitur hasil RFE
    raw = {"Glucose": glucose, "BloodPressure": blood_pressure,
           "Insulin": insulin, "BMI": bmi}
    row = [raw[feat] for feat in selected_features]

    X = np.array([row])
    X_scaled = scaler.transform(X)
    X_seq = np.repeat(X_scaled[:, np.newaxis, :], TIME_STEPS, axis=1)

    raw_pred = float(model.predict(X_seq, verbose=0)[0][0])
    label = "Diabetic" if raw_pred >= 0.5 else "Non-Diabetic"
    confidence = raw_pred if label == "Diabetic" else (1 - raw_pred)

    return {"label": label, "confidence": round(confidence, 4)}


if __name__ == "__main__":
    if len(sys.argv) != 5:
        print(json.dumps({
            "error": "Usage: python predict.py <glucose> <blood_pressure> <insulin> <bmi>"
        }))
        sys.exit(1)

    try:
        glucose = float(sys.argv[1])
        bp = float(sys.argv[2])
        insulin = float(sys.argv[3])
        bmi = float(sys.argv[4])
        result = predict(glucose, bp, insulin, bmi)
        print(json.dumps(result))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)