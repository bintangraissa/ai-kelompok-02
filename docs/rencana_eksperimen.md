# RENCANA EKSPERIMEN
## Klasifikasi Tingkat Risiko Stres Mahasiswa

### 1. Tujuan Eksperimen

Membandingkan performa beberapa algoritma Machine Learning dalam mengklasifikasikan tingkat risiko stres mahasiswa ke dalam kategori rendah, sedang, dan tinggi.

### 2. Dataset

Dataset awal menggunakan 800 respons sintetis dengan tiga kategori:
- Rendah: 41,9%
- Sedang: 38,9%
- Tinggi: 19,2%

### 3. Algoritma yang Digunakan

1. Dummy Classifier sebagai baseline.
2. Logistic Regression.
3. Random Forest.
4. Multi-Layer Perceptron (MLP).

### 4. Tahapan Eksperimen

1. Memuat dataset.
2. Melakukan pemeriksaan dan preprocessing data.
3. Memisahkan data menjadi 80% data training dan 20% data testing menggunakan stratified split.
4. Melakukan pelatihan empat model.
5. Melakukan evaluasi menggunakan 5-Fold Cross Validation.
6. Membandingkan nilai Macro F1 dan Recall kelas tinggi.
7. Melakukan perbaikan model menggunakan class weight dan GridSearchCV dengan scoring Macro F1.
8. Menentukan aturan prioritas kelas tinggi berdasarkan hasil Cross Validation.
9. Melakukan evaluasi akhir menggunakan data testing.

### 5. Metrik Evaluasi

- Macro F1: mengukur rata-rata F1 dari ketiga kelas dengan bobot yang sama.
- Recall kelas tinggi: mengukur kemampuan model menemukan mahasiswa dalam kategori risiko tinggi.
- Confusion Matrix: menunjukkan jumlah prediksi benar dan salah pada ketiga kelas.

### 6. Target Eksperimen

- Macro F1 minimal 0,65.
- Recall kelas tinggi minimal 0,75.
- Jumlah kasus tinggi yang diprediksi rendah maksimal 3.

### 7. Hasil yang Diharapkan

Memperoleh model klasifikasi yang memiliki performa baik, terutama dalam mendeteksi kategori risiko tinggi, sehingga dapat membantu konselor menentukan prioritas tawaran konseling.