# DOKUMEN DESAIN SISTEM
## Klasifikasi Tingkat Risiko Stres Mahasiswa

### 1. Gambaran Umum Sistem

Sistem ini merupakan aplikasi berbasis Artificial Intelligence yang digunakan untuk membantu konselor kampus dalam memprioritaskan mahasiswa berdasarkan tingkat risiko stres.

Sistem menerima masukan berupa jawaban kuesioner mahasiswa, kemudian memproses data menggunakan model Machine Learning untuk menghasilkan klasifikasi risiko stres rendah, sedang, atau tinggi.

Sistem bukan alat diagnosis medis dan hasilnya harus ditinjau oleh konselor.

### 2. Input Sistem

Data yang digunakan sebagai masukan meliputi:
- Semester
- Beban SKS
- Jam tidur
- Jam kerja
- Jam layar
- Olahraga per minggu
- Dukungan sosial
- IPK

Jenis kelamin tidak digunakan sebagai fitur prediksi, tetapi digunakan untuk audit fairness.

### 3. Proses Sistem

1. Mahasiswa mengisi kuesioner.
2. Sistem melakukan validasi jawaban.
3. Data diproses menggunakan preprocessing.
4. Model Machine Learning melakukan klasifikasi.
5. Sistem menghasilkan kategori risiko dan tiga probabilitas.
6. Hasil ditampilkan dengan pesan rujukan.
7. Konselor dapat melihat daftar prioritas melalui halaman khusus.

### 4. Output Sistem

Sistem menghasilkan:
- Kategori risiko stres: rendah, sedang, atau tinggi.
- Probabilitas setiap kategori.
- Pesan rekomendasi atau rujukan konseling.
- Daftar responden berisiko tinggi untuk ditinjau konselor.

### 5. Teknologi

- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- SQLite
- HTML dan CSS

### 6. Keamanan dan Etika

- Tidak menyimpan nama dan NIM.
- Menggunakan ID responden acak.
- Menampilkan informasi bahwa hasil bukan diagnosis.
- Membatasi akses hasil kepada konselor berwenang.
- Menggunakan persetujuan responden jika mengumpulkan data tambahan.

### 7. Arsitektur Sistem

Kuesioner → Validasi Data → Preprocessing → Model Machine Learning → Hasil Klasifikasi → Halaman Prioritas Konselor.