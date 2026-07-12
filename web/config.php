<?php
/**
 * config.php
 * Koneksi database MySQL (XAMPP default: host localhost, user root, tanpa password)
 * dan path ke interpreter Python + model AI.
 */

// --- Koneksi database ---
$DB_HOST = "localhost";
$DB_USER = "root";
$DB_PASS = "";
$DB_NAME = "diabetes_system";

$conn = new mysqli($DB_HOST, $DB_USER, $DB_PASS, $DB_NAME);
if ($conn->connect_error) {
    die("Koneksi database gagal: " . $conn->connect_error);
}

// --- Path ke Python & script prediksi AI ---
// Sesuaikan PYTHON_PATH dengan lokasi python di komputer Anda.
// Windows contoh: "C:\\Python311\\python.exe"
// Linux/Mac contoh: "python3"
define("PYTHON_PATH", "python");
define("PREDICT_SCRIPT", realpath(__DIR__ . "/../model/predict.py"));