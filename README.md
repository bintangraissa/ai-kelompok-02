# Klasifikasi Tingkat Risiko Stres Mahasiswa

## Artificial Intelligence – Kelompok 2
Program Studi: S1 Informatika  
Fakultas     : Teknik  
Universitas  : Universitas Negeri Padang  
Mata Kuliah  : Artificial Intelligence

## Deskripsi Proyek

Proyek ini bertujuan membangun sistem klasifikasi tingkat risiko stres mahasiswa menggunakan pendekatan Artificial Intelligence (AI) berdasarkan data kuesioner sederhana.

Sistem mengklasifikasikan tingkat risiko stres mahasiswa ke dalam tiga kategori, yaitu:
- Rendah
- Sedang
- Tinggi

Hasil klasifikasi digunakan untuk membantu konselor kampus dalam menentukan prioritas tawaran layanan konseling kepada mahasiswa yang membutuhkan perhatian lebih.

**Penting:** Sistem ini bukan alat diagnosis medis atau psikologis. Hasil prediksi hanya digunakan sebagai informasi pendukung dan harus ditinjau oleh konselor.

## Tujuan Proyek

1. Mengembangkan model klasifikasi risiko stres mahasiswa.
2. Membandingkan performa beberapa algoritma Machine Learning.
3. Mengukur performa menggunakan Macro F1 dan Recall kelas tinggi.
4. Mengidentifikasi faktor yang berkaitan dengan risiko stres tinggi.
5. Mengembangkan aplikasi screening sederhana berbasis Flask.
6. Memperhatikan aspek privasi, keamanan, dan etika penggunaan data.

## Metode dan Algoritma

Model yang digunakan:
- Baseline (Dummy Classifier)
- Logistic Regression
- Random Forest
- Multi-Layer Perceptron (MLP)

Teknik evaluasi:
- 5-Fold Cross Validation
- Confusion Matrix 3×3
- Macro F1-Score
- Recall kelas tinggi

## Teknologi

- Python
- Pandas dan NumPy
- Scikit-learn
- Flask
- SQLite
- HTML dan CSS
- Git dan GitHub

## Struktur Repository

ai-kelompok-02/
├── app/          # Aplikasi Flask
├── database/     # Database SQLite
├── dataset/      # Dataset proyek
├── docs/         # Dokumentasi proyek
├── laporan/      # Laporan akhir
├── logbook/      # Catatan kegiatan anggota
├── models/       # Model AI yang telah dilatih
├── notebooks/    # Eksperimen dan analisis data
├── src/          # Source code utama
├── testing/      # Pengujian sistem
├── README.md
└── requirements.txt

## Target Keberhasilan

- Macro F1 minimal 0,65.
- Recall kelas tinggi minimal 0,75.
- Kasus risiko tinggi yang diprediksi rendah maksimal 3.
- Minimal 4 dari 6 skenario pengujian aplikasi berhasil.

## Etika dan Privasi

- Tidak mengumpulkan nama dan NIM responden.
- Pengumpulan data tambahan harus disertai persetujuan.
- Hasil klasifikasi bukan diagnosis.
- Informasi risiko hanya boleh diakses pihak konselor berwenang.
- Mahasiswa berhak menolak tawaran konseling.

## Tim Pengembang

Kelompok 2 – S1 Informatika  
Universitas Negeri Padang

| Peran                      | Tanggung Jawab                    |
|----------------------------|-----------------------------------|
| Project Manager            | Perencanaan dan koordinasi proyek |
| Data Engineer              | Pengolahan dan persiapan dataset  |
| Model Engineer             | Pengembangan dan evaluasi model   |
| App / Integration Engineer | Pengembangan aplikasi Flask       |
| QA & Ethics Officer        | Pengujian dan evaluasi etika      |

Nama anggota:

1. Project Manager    : [Bintang Raissa NIM 25343047]
2. Data Engineer      : [Satria Ilahi NIM 25343032 dan Fisabli Ibram Putra NIM 25343116]
3. Model Engineer     : [Muhammad Farel Alshadiqi NIM 25343138 dan Alfarez Pratama NIM 25343097]
4. App Engineer       : [Dafa Said Albaihaqi NIM 25343048]
5. QA & Ethics Officer: [Alif Habib Arrahman NIM 25343098 dan Zalika Naifah Azura NIM 25343161]

## Status Proyek

Dalam tahap pengembangan (Development).

## Lisensi

Proyek ini dikembangkan untuk keperluan akademik mata kuliah Artificial Intelligence.