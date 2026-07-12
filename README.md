# Sistem Prediksi Diabetes Berbasis AI (RFE-GRU)

Sistem prediksi risiko diabetes berbasis machine learning, dijalankan
sebagai aplikasi web lokal (XAMPP: PHP + MySQL) yang memanggil model AI
(Python/TensorFlow) untuk melakukan prediksi.

---

## 1. Motivasi & Dasar Ilmiah

Proyek ini dibangun berdasarkan paper internasional:

> Elshewey, A. M., Shams, M. Y., & Tarek, Z. (2025). **"A novel RFE-GRU
> model for diabetes classification using PIMA Indian dataset."**
> *Scientific Reports*, 15, 982. https://doi.org/10.1038/s41598-024-82420-9
> (Open Access, 42 sitasi)

**Dataset**: PIMA Indians Diabetes Dataset — 768 pasien perempuan, 8 fitur
klinis. Tersedia di Mendeley Data:
https://data.mendeley.com/datasets/pd64hfttwy/1

**Temuan sebelum membangun sistem ini**: paper tersebut hanya melakukan
eksperimen di **Jupyter Notebook** (dinyatakan eksplisit di bagian
"Results and discussion") — model RFE-GRU mereka **belum pernah
diimplementasikan menjadi sistem/aplikasi nyata**. Rencana masa depan yang
disebut penulis hanya "menjajaki model fuzzy/neutrosophic", bukan
membangun sistem yang bisa dipakai pengguna.

**Motivasi proyek ini**: mengimplementasikan algoritma RFE-GRU dari paper
tersebut (akurasi 90,7%, AUC 0,9278) menjadi **sistem yang benar-benar
dapat dipakai** oleh tenaga medis/puskesmas — input data klinis pasien,
prediksi otomatis, riwayat tersimpan di database — mengisi gap antara
riset akademik dan alat bantu skrining nyata.

## 2. Ringkasan Algoritma (dari paper)

1. **Mean imputation** — nilai 0 yang tidak masuk akal secara medis
   (Glucose, BloodPressure, SkinThickness, Insulin, BMI) diganti rata-rata.
2. **Normalisasi Min-Max** ke rentang (0,1).
3. **Recursive Feature Elimination (RFE)** — dari 8 fitur, dipilih 4 fitur
   terpenting: **Glucose, BloodPressure, Insulin, BMI**.
4. **GRU (Gated Recurrent Unit)** — 64 hidden unit, 8 time steps, batch
   size 32, learning rate 0,01, 200 epoch, optimizer Adam, output sigmoid.
5. Split data 80:20.

Hasil paper: Akurasi 90,7% | F1 90,5% | Recall 90,7% | Precision 90,5% | AUC 0,9278
— mengungguli Logistic Regression, Random Forest, Histogram Gradient
Boosting, KNN, dan Naive Bayes pada dataset yang sama.

## 3. Arsitektur Sistem

```
[ Browser ]
     │ input data pasien (Glucose, BP, Insulin, BMI)
     ▼
[ PHP/Apache (XAMPP) ]  --- shell_exec --->  [ predict.py (Python/TensorFlow) ]
     │                                              │
     │ simpan hasil                                 │ load diabetes_model.h5 + scaler
     ▼                                              ▼
[ MySQL: diabetes_system.predictions ]      [ Model RFE-GRU ]
```

## 4. Struktur Folder

```
diabetes-detection-system/
├── README.md
├── model/
│   ├── train_model.py        # training model (algoritma RFE-GRU dari paper)
│   ├── predict.py             # inferensi, dipanggil dari PHP
│   ├── diabetes_model.h5      # (dihasilkan setelah training)
│   ├── scaler.save            # (dihasilkan setelah training)
│   └── selected_features.json # (dihasilkan setelah training)
└── web/                       # taruh folder ini di htdocs XAMPP
    ├── config.php
    ├── index.php              # form input data pasien
    ├── predict.php            # proses prediksi + simpan DB
    ├── history.php            # riwayat prediksi
    ├── assets/style.css
    └── db/diabetes_db.sql     # skema database
```

## 5. Cara Menjalankan di Localhost (XAMPP)

### a. Siapkan dataset & model
1. Download dataset dari Mendeley Data:
   https://data.mendeley.com/datasets/pd64hfttwy/1 → simpan sebagai
   `model/dataset/diabetes.csv`
2. Install dependency Python:
   ```
   pip install tensorflow scikit-learn pandas numpy joblib
   ```
3. Latih model:
   ```
   cd model
   python train_model.py
   ```
   Menghasilkan `diabetes_model.h5`, `scaler.save`, `selected_features.json`.

### b. Siapkan XAMPP
1. Install XAMPP (https://www.apachefriends.org), aktifkan **Apache** dan **MySQL**.
2. Copy folder `web/` ke `C:\xampp\htdocs\diabetes-detection-system\`
   (atau path serupa di Linux/Mac).
3. Copy juga folder `model/` (berisi `predict.py` + hasil training) ke
   root project yang sama, satu level dengan `web/`.
4. Buka **phpMyAdmin**, import `web/db/diabetes_db.sql`.
5. Sesuaikan `PYTHON_PATH` di `web/config.php` dengan lokasi Python Anda.
6. Buka browser: **http://localhost/diabetes-detection-system/web/**

## 6. Upload ke GitHub & Undang Kolaborator

Sama seperti proyek sebelumnya — saya tidak memiliki akses ke akun GitHub
Anda, jadi jalankan langkah berikut sendiri:

```bash
cd diabetes-detection-system
git init
git add .
git commit -m "Initial commit: Sistem Prediksi Diabetes Berbasis AI (RFE-GRU)"
git branch -M main
git remote add origin https://github.com/<username-anda>/diabetes-detection-system.git
git push -u origin main
```

**Undang kolaborator** (Ahmad Ilham / pacekonathyo):
1. Repo GitHub → **Settings** → **Collaborators** → **Add people**
2. Masukkan username `pacekonathyo` (https://github.com/pacekonathyo)
3. Klik **Add pacekonathyo to this repository**
4. Ahmad Ilham menerima undangan lewat email dan klik **Accept invitation**

## 7. Disclaimer

Sistem ini adalah alat bantu skrining/edukasi berbasis AI, **bukan
pengganti diagnosis medis resmi**. Hasil "Diabetic" harus selalu
dikonfirmasi tenaga medis menggunakan pemeriksaan standar (HbA1c, gula
darah puasa, tes toleransi glukosa oral).
