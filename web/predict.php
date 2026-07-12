<?php require_once "config.php"; ?>
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Hasil Prediksi - Sistem Prediksi Diabetes</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<div class="container">
    <header>
        <h1>💉 Hasil Prediksi</h1>
        <nav><a href="index.php">Prediksi Baru</a> | <a href="history.php">Riwayat</a></nav>
    </header>
    <main>
<?php

if ($_SERVER["REQUEST_METHOD"] !== "POST") {
    echo "<p class='error'>Akses tidak valid.</p></main></div></body></html>";
    exit;
}

$patient_name = trim($_POST["patient_name"] ?? "");
$glucose = floatval($_POST["glucose"] ?? 0);
$bp = floatval($_POST["blood_pressure"] ?? 0);
$insulin = floatval($_POST["insulin"] ?? 0);
$bmi = floatval($_POST["bmi"] ?? 0);

// --- Panggil model AI (predict.py) ---
$python = PYTHON_PATH;
$script = PREDICT_SCRIPT;
$cmd = "$python " . escapeshellarg($script) . " "
     . escapeshellarg($glucose) . " "
     . escapeshellarg($bp) . " "
     . escapeshellarg($insulin) . " "
     . escapeshellarg($bmi) . " 2>&1";

$output = shell_exec($cmd);

// TensorFlow sering mencetak baris log/warning sebelum hasil JSON.
// Ambil hanya baris terakhir yang tidak kosong sebagai JSON hasil prediksi.
$lines = array_filter(array_map("trim", explode("\n", trim($output))));
$lastLine = end($lines);
$result = json_decode($lastLine, true);

if (!$result || isset($result["error"])) {
    $errMsg = $result["error"] ?? "Output model tidak valid: " . htmlspecialchars($output);
    echo "<p class='error'>Prediksi AI gagal: {$errMsg}</p>";
    echo "<p class='hint'>Pastikan Python, TensorFlow, scikit-learn, joblib, dan file model (diabetes_model.h5) sudah tersedia. Lihat README.md.</p>";
    echo "</main></div></body></html>";
    exit;
}

$label = $result["label"];
$confidence = $result["confidence"];

// --- Simpan ke database ---
$stmt = $conn->prepare(
    "INSERT INTO predictions (patient_name, glucose, blood_pressure, insulin, bmi, predicted_label, confidence)
     VALUES (?, ?, ?, ?, ?, ?, ?)"
);
$stmt->bind_param("sdddssd", $patient_name, $glucose, $bp, $insulin, $bmi, $label, $confidence);
$stmt->execute();
$stmt->close();

$badgeClass = $label === "Diabetic" ? "badge-danger" : "badge-success";
$confidencePct = round($confidence * 100, 2);
?>
        <div class="card result-card">
            <div>
                <p><strong>Pasien:</strong> <?= htmlspecialchars($patient_name ?: "-") ?></p>
                <p><strong>Glucose:</strong> <?= htmlspecialchars($glucose) ?> mg/dL &nbsp;
                   <strong>Blood Pressure:</strong> <?= htmlspecialchars($bp) ?> mmHg</p>
                <p><strong>Insulin:</strong> <?= htmlspecialchars($insulin) ?> mu U/ml &nbsp;
                   <strong>BMI:</strong> <?= htmlspecialchars($bmi) ?> kg/m²</p>
                <p><strong>Hasil:</strong> <span class="badge <?= $badgeClass ?>"><?= htmlspecialchars($label) ?></span></p>
                <p><strong>Tingkat Keyakinan:</strong> <?= $confidencePct ?>%</p>
                <?php if ($label === "Diabetic"): ?>
                    <p class="warning">⚠️ Pasien terindikasi berisiko diabetes. Segera konsultasikan ke tenaga medis untuk pemeriksaan lanjutan (HbA1c, tes gula darah puasa, dll).</p>
                <?php else: ?>
                    <p class="ok">✅ Tidak terdeteksi indikasi risiko diabetes berdasarkan data ini.</p>
                <?php endif; ?>
            </div>
        </div>
        <p><a href="index.php">← Prediksi pasien lain</a></p>
    </main>
</div>
</body>
</html>