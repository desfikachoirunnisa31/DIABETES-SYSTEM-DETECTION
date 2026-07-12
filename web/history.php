<?php require_once "config.php"; ?>
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Riwayat Prediksi - Sistem Prediksi Diabetes</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<div class="container">
    <header>
        <h1>💉 Riwayat Prediksi</h1>
        <nav><a href="index.php">Prediksi Baru</a> | <a href="history.php">Riwayat</a></nav>
    </header>
    <main>
        <table class="history-table">
            <thead>
                <tr>
                    <th>#</th><th>Pasien</th><th>Glucose</th><th>BP</th><th>Insulin</th>
                    <th>BMI</th><th>Hasil</th><th>Keyakinan</th><th>Waktu</th>
                </tr>
            </thead>
            <tbody>
<?php
$result = $conn->query("SELECT * FROM predictions ORDER BY created_at DESC");
if ($result && $result->num_rows > 0):
    while ($row = $result->fetch_assoc()):
        $badgeClass = $row["predicted_label"] === "Diabetic" ? "badge-danger" : "badge-success";
?>
                <tr>
                    <td><?= $row["id"] ?></td>
                    <td><?= htmlspecialchars($row["patient_name"] ?: "-") ?></td>
                    <td><?= $row["glucose"] ?></td>
                    <td><?= $row["blood_pressure"] ?></td>
                    <td><?= $row["insulin"] ?></td>
                    <td><?= $row["bmi"] ?></td>
                    <td><span class="badge <?= $badgeClass ?>"><?= htmlspecialchars($row["predicted_label"]) ?></span></td>
                    <td><?= round($row["confidence"] * 100, 2) ?>%</td>
                    <td><?= $row["created_at"] ?></td>
                </tr>
<?php
    endwhile;
else:
    echo "<tr><td colspan='9'>Belum ada data prediksi.</td></tr>";
endif;
?>
            </tbody>
        </table>
    </main>
</div>
</body>
</html>
