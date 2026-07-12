-- ============================================================
-- Database untuk Sistem Prediksi Diabetes Berbasis AI (RFE-GRU)
-- Import lewat phpMyAdmin (XAMPP) sebelum menjalankan aplikasi.
-- ============================================================

CREATE DATABASE IF NOT EXISTS diabetes_system
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE diabetes_system;

CREATE TABLE IF NOT EXISTS predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_name VARCHAR(150) DEFAULT NULL,
    glucose DECIMAL(6,2) NOT NULL,
    blood_pressure DECIMAL(6,2) NOT NULL,
    insulin DECIMAL(6,2) NOT NULL,
    bmi DECIMAL(5,2) NOT NULL,
    predicted_label ENUM('Diabetic', 'Non-Diabetic') NOT NULL,
    confidence DECIMAL(5,4) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
