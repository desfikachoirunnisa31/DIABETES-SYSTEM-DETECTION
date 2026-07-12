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

konfirmasi tenaga medis menggunakan pemeriksaan standar (HbA1c, gula
darah puasa, tes toleransi glukosa oral).
