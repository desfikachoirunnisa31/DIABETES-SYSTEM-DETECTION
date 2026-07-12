<?php require_once "config.php"; ?>
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Sistem Prediksi Diabetes Berbasis AI</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<div class="container">
    <header>
        <h1>💉 Sistem Prediksi Risiko Diabetes</h1>
        <p>Algoritma: <strong>RFE-GRU</strong> (Recursive Feature Elimination + Gated Recurrent Unit) —
        diadaptasi dari paper Elshewey, Shams &amp; Tarek (2025), <em>Scientific Reports</em>,
        DOI: 10.1038/s41598-024-82420-9</p>
        <nav><a href="index.php">Prediksi Baru</a> | <a href="history.php">Riwayat</a></nav>
    </header>

    <main>
        <form action="predict.php" method="POST" class="card">
            <label>Nama Pasien (opsional)</label>
            <input type="text" name="patient_name" placeholder="Contoh: Ahmad Ilham">

            <label>Glucose (mg/dL) <span class="hint">— konsentrasi glukosa plasma</span></label>
            <input type="number" step="0.01" name="glucose" required placeholder="Contoh: 120">

            <label>Blood Pressure (mm Hg) <span class="hint">— tekanan darah diastolik</span></label>
            <input type="number" step="0.01" name="blood_pressure" required placeholder="Contoh: 70">

            <label>Insulin (mu U/ml) <span class="hint">— insulin serum 2 jam</span></label>
            <input type="number" step="0.01" name="insulin" required placeholder="Contoh: 80">

            <label>BMI (kg/m²) <span class="hint">— indeks massa tubuh</span></label>
            <input type="number" step="0.01" name="bmi" required placeholder="Contoh: 28.5">

            <button type="submit">🔬 Prediksi Sekarang</button>
        </form>

        <p class="hint">
            Catatan: keempat fitur di atas dipilih otomatis oleh algoritma RFE pada paper
            acuan sebagai fitur paling berpengaruh terhadap risiko diabetes.
        </p>
    </main>

    <footer>
        <p>Dataset: PIMA Indians Diabetes Dataset (Mendeley Data) &mdash;
        <a href="https://data.mendeley.com/datasets/pd64hfttwy/1" target="_blank">data.mendeley.com/datasets/pd64hfttwy/1</a></p>
    </footer>
</div>
</body>
</html>
