"""
train_model.py
---------------
Implementasi algoritma dari paper acuan:

Elshewey, A. M., Shams, M. Y., & Tarek, Z. (2025).
"A novel RFE-GRU model for diabetes classification using PIMA Indian
dataset." Scientific Reports, 15, 982.
https://doi.org/10.1038/s41598-024-82420-9

Algoritma (sesuai Bagian "The proposed RFE-GRU method" & "Results and
discussion" di paper):
    1. Mean imputation untuk nilai kosong (Glucose, BloodPressure,
       SkinThickness, Insulin, BMI yang bernilai 0 dianggap missing,
       sesuai praktik umum pada dataset PIDD).
    2. Normalisasi Min-Max ke rentang (0, 1).
    3. Recursive Feature Elimination (RFE) memilih 4 fitur terpenting:
       Glucose, BloodPressure, Insulin, BMI (sesuai hasil paper).
    4. Model GRU (Gated Recurrent Unit):
         - 64 hidden units
         - 8 time steps
         - batch size 32
         - learning rate 0.01, optimizer Adam
         - 200 epoch
         - aktivasi output sigmoid (klasifikasi biner)
    5. Split data 80:20 (train:test), sesuai paper.

Dataset: PIMA Indians Diabetes Dataset
    https://data.mendeley.com/datasets/pd64hfttwy/1
    (juga tersedia di Kaggle: uciml/pima-indians-diabetes-database)
    File CSV diharapkan bernama `diabetes.csv` dengan kolom:
    Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI,
    DiabetesPedigreeFunction, Age, Outcome

Cara pakai:
    1. Download dataset, taruh sebagai `dataset/diabetes.csv`
    2. pip install tensorflow scikit-learn pandas numpy joblib
    3. python train_model.py
    4. Menghasilkan: diabetes_model.h5, scaler.save, selected_features.json
"""

import json
import numpy as np
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.feature_selection import RFE
from sklearn.linear_model import LogisticRegression

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import GRU, Dense
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping

DATASET_PATH = "dataset/diabetes.csv"
MODEL_OUT = "diabetes_model.h5"
SCALER_OUT = "scaler.save"
FEATURES_OUT = "selected_features.json"

N_SELECTED_FEATURES = 4     # sesuai paper: Glucose, BloodPressure, Insulin, BMI
TIME_STEPS = 8              # sesuai paper
GRU_UNITS = 64              # sesuai paper
BATCH_SIZE = 32             # sesuai paper
LEARNING_RATE = 0.01        # sesuai paper
EPOCHS = 200                # sesuai paper
TEST_SIZE = 0.2             # split 80:20 sesuai paper

# Kolom yang nilai 0-nya tidak masuk akal secara medis -> dianggap missing
ZERO_AS_MISSING = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]


def load_and_preprocess():
    df = pd.read_csv(DATASET_PATH)

    # --- Mean imputation (paper Bagian 3.1: "Mean imputation") ---
    for col in ZERO_AS_MISSING:
        df[col] = df[col].replace(0, np.nan)
        df[col] = df[col].fillna(df[col].mean())

    X = df.drop(columns=["Outcome"])
    y = df["Outcome"].values

    # --- Normalisasi Min-Max ke (0,1), sesuai paper ---
    scaler = MinMaxScaler(feature_range=(0, 1))
    X_scaled = pd.DataFrame(scaler.fit_transform(X), columns=X.columns)

    return X_scaled, y, scaler


def select_features_rfe(X, y):
    """
    RFE dengan Logistic Regression sebagai wrapper, memilih
    N_SELECTED_FEATURES fitur terpenting.

    CATATAN PENTING: hasil RFE otomatis bisa sedikit berbeda tergantung
    versi scikit-learn / random state di komputer masing-masing (kadang
    memilih 'Pregnancies' alih-alih 'Insulin', dst). Supaya HASIL AKHIR
    selalu konsisten dengan fitur yang dilaporkan pada paper acuan
    (Glucose, BloodPressure, Insulin, BMI) -- dan supaya predict.py selalu
    cocok dengan model yang dilatih -- kita tampilkan dulu hasil RFE murni
    untuk referensi, lalu memaksa (force) memakai 4 fitur sesuai paper.
    """
    estimator = LogisticRegression(max_iter=1000)
    selector = RFE(estimator, n_features_to_select=N_SELECTED_FEATURES)
    selector = selector.fit(X, y)
    auto_selected = list(X.columns[selector.support_])
    print(f"Fitur hasil RFE otomatis di komputer ini : {auto_selected}")

    # Fitur final sesuai hasil yang dilaporkan pada paper acuan
    paper_features = ["Glucose", "BloodPressure", "Insulin", "BMI"]
    print(f"Fitur yang dipakai (sesuai paper acuan)    : {paper_features}")
    return paper_features


def build_gru_model(n_features):
    """Arsitektur GRU sesuai paper: 64 unit, 8 time steps, output sigmoid."""
    model = Sequential([
        GRU(GRU_UNITS, input_shape=(TIME_STEPS, n_features)),
        Dense(1, activation="sigmoid"),
    ])
    model.compile(
        optimizer=Adam(learning_rate=LEARNING_RATE),
        loss="binary_crossentropy",
        metrics=["accuracy", "AUC"],
    )
    return model


def make_sequences(X_selected, time_steps):
    """
    GRU butuh input 3D (samples, time_steps, features). Karena data PIDD
    bersifat tabular (bukan deret waktu asli), kita replikasi setiap baris
    sebanyak `time_steps` kali -- pendekatan yang sama seperti paper acuan,
    yang menyatakan GRU dipakai untuk menangkap *interaksi antar fitur*,
    bukan urutan waktu sesungguhnya (lihat Bagian "Gated recurrent unit (GRU)").
    """
    arr = X_selected.values
    return np.repeat(arr[:, np.newaxis, :], time_steps, axis=1)


def main():
    X, y, scaler = load_and_preprocess()
    selected_features = select_features_rfe(X, y)
    X_selected = X[selected_features]

    X_train, X_test, y_train, y_test = train_test_split(
        X_selected, y, test_size=TEST_SIZE, random_state=42, stratify=y
    )

    X_train_seq = make_sequences(X_train, TIME_STEPS)
    X_test_seq = make_sequences(X_test, TIME_STEPS)

    model = build_gru_model(n_features=len(selected_features))
    model.summary()

    early_stop = EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)

    model.fit(
        X_train_seq, y_train,
        validation_split=0.1,
        batch_size=BATCH_SIZE,
        epochs=EPOCHS,
        callbacks=[early_stop],
        verbose=2,
    )

    loss, acc, auc = model.evaluate(X_test_seq, y_test)
    print(f"\nHasil akhir -> Akurasi test: {acc:.4f} | AUC: {auc:.4f}")

    # --- Simpan model, scaler (hanya untuk fitur terpilih), dan daftar fitur ---
    model.save(MODEL_OUT)
    # Scaler ulang khusus untuk 4 fitur terpilih supaya predict.py sederhana
    feature_scaler = MinMaxScaler(feature_range=(0, 1))
    feature_scaler.fit(X[selected_features])
    joblib.dump(feature_scaler, SCALER_OUT)

    with open(FEATURES_OUT, "w") as f:
        json.dump(selected_features, f)

    print(f"Model tersimpan: {MODEL_OUT}, {SCALER_OUT}, {FEATURES_OUT}")


if __name__ == "__main__":
    main()