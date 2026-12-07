# TEAM ROLES – KELOMPOK 2

## 1. Informasi Proyek

| Keterangan     | Detail                                     |
|-------------=--|--------------------------------------------|
| Nama Proyek    | Klasifikasi Tingkat Risiko Stres Mahasiswa |
| Mata Kuliah    | Artificial Intelligence                    |
| Kelompok       | Kelompok 2                                 |
| Program Studi  | S1 Informatika                             |
| Fakultas       | Teknik                                     |
| Universitas    | Universitas Negeri Padang                  |
| Dosen Pengampu | Dr. Yeka Hendriyani, S.Kom., M.Kom         |

## 2. Tujuan Pembagian Tugas

Dokumen ini menjelaskan pembagian peran, tanggung jawab, dan tugas setiap anggota Kelompok 2 dalam pengembangan proyek klasifikasi tingkat risiko stres mahasiswa menggunakan Artificial Intelligence.

Pembagian tugas dilakukan agar setiap anggota memiliki tanggung jawab yang jelas, pekerjaan dapat dikoordinasikan dengan baik, dan seluruh target proyek dapat diselesaikan sesuai timeline yang telah ditentukan.

## 3. Struktur Tim dan Pembagian Peran

Proyek ini dikerjakan oleh lima mahasiswa dengan pembagian peran sebagai berikut:

|No.| Posisi                     | Nama Anggota                                                             |
|---|----------------------------|--------------------------------------------------------------------------|
| 1 | Ketua / Project Manager    | [Bintang Raissa NIM 25343047]                                            |
| 2 | Data Engineer              | [Satria Ilahi NIM 25343032 dan Fisabli Ibram Putra NIM 25343116]         |
| 3 | Model Engineer             | [Muhammad Farel Alshadiqi NIM 25343138 dan Alfarez Pratama NIM 25343097] |
| 4 | App / Integration Engineer | [Dafa Said Albaihaqi NIM 25343048]                                       |
| 5 | QA & Ethics Officer        | [Alif Habib Arrahman NIM 25343098 dan Zalika Naifah Azura NIM 25343161]  |

## 4. Tanggung Jawab Setiap Anggota

### 4.1 Ketua / Project Manager (PM)

Bertanggung jawab mengatur, mengoordinasikan, dan mengawasi seluruh kegiatan proyek dari tahap perencanaan hingga penyelesaian.

Tugas:
- Merumuskan kebutuhan proyek bersama konselor melalui wawancara atau simulasi.
- Menyusun Project Charter.
- Mengatur pembagian tugas dan tanggung jawab anggota.
- Membuat dan mengelola papan Kanban untuk memantau progres pekerjaan.
- Memastikan setiap anggota menjalankan tugas sesuai tanggung jawabnya.
- Memantau timeline dan deadline setiap tahapan proyek.
- Mengoordinasikan penyusunan laporan teknis.
- Memastikan seluruh hasil pekerjaan terdokumentasi dengan baik di repository GitHub.
- Mengoordinasikan persiapan presentasi akhir.

### 4.2 Data Engineer

Bertanggung jawab menyiapkan, mengelola, dan memastikan kualitas dataset yang digunakan dalam proses klasifikasi.

Tugas:
- Menyiapkan data sintetis dan/atau kuesioner tambahan dengan persetujuan responden.
- Mengumpulkan dan mengelola dataset.
- Menyusun kamus data (data dictionary).
- Melakukan eksplorasi data (Exploratory Data Analysis).
- Memeriksa distribusi setiap kelas risiko stres.
- Membersihkan data dan menangani data yang tidak valid.
- Menghapus informasi identitas responden.
- Menyiapkan dataset agar dapat digunakan oleh Model Engineer.

### 4.3 Model Engineer

Bertanggung jawab mengembangkan, melatih, dan mengevaluasi model Machine Learning untuk mengklasifikasikan tingkat risiko stres mahasiswa.

Tugas:
- Mengembangkan model klasifikasi multi-kelas.
- Membuat model Baseline menggunakan Dummy Classifier.
- Mengembangkan Logistic Regression, Random Forest, dan MLP.
- Menggunakan StandardScaler dalam Pipeline sesuai kebutuhan model.
- Melakukan evaluasi menggunakan 5-Fold Cross Validation.
- Menghitung Macro F1 dan Recall kelas tinggi.
- Membuat confusion matrix 3×3 dan classification report.
- Melakukan perbaikan model menggunakan class weight dan GridSearchCV.
- Mengembangkan aturan keputusan untuk memprioritaskan kelas risiko tinggi.
- Menganalisis kesalahan klasifikasi, khususnya risiko tinggi yang diprediksi rendah.
- Menyerahkan model terbaik kepada App / Integration Engineer.

### 4.4 App / Integration Engineer

Bertanggung jawab mengintegrasikan model Machine Learning ke dalam aplikasi berbasis Flask.

Tugas:
- Membuat form kuesioner untuk memasukkan jawaban mahasiswa.
- Mengembangkan endpoint Flask POST `/screening`.
- Mengintegrasikan model klasifikasi ke dalam aplikasi.
- Menampilkan kategori risiko dan tiga probabilitas hasil prediksi.
- Menampilkan pesan rujukan dan informasi bahwa hasil bukan diagnosis.
- Membuat halaman konselor `/prioritas`.
- Menampilkan daftar ID responden dengan risiko tinggi tanpa identitas pribadi.
- Mengintegrasikan database SQLite untuk pencatatan log tanpa data identitas.
- Memastikan aplikasi dapat berjalan dan digunakan sesuai rancangan sistem.

### 4.5 QA & Ethics Officer

Bertanggung jawab memastikan kualitas aplikasi, pengujian sistem, serta penerapan prinsip etika dan perlindungan privasi data.

Tugas:
- Menyusun lembar persetujuan responden jika menggunakan kuesioner tambahan.
- Memastikan dataset tidak memuat nama dan NIM.
- Melakukan kajian UU No. 27 Tahun 2022 tentang Perlindungan Data Pribadi (UU PDP).
- Melakukan audit fairness berdasarkan jenis kelamin.
- Membandingkan Recall kelas tinggi antara mahasiswa laki-laki dan perempuan.
- Menyusun model card.
- Menyiapkan skenario pengujian aplikasi.
- Menguji enam skenario yang ditentukan dalam panduan proyek.
- Memeriksa validasi input dan keamanan pencatatan log.
- Memastikan hasil sistem tidak digunakan sebagai alat diagnosis.
- Memastikan informasi risiko hanya dapat diakses konselor yang berwenang.

## 5. Koordinasi Antaranggota

Setiap anggota bertanggung jawab atas hasil pekerjaannya dan wajib berkoordinasi dengan anggota lain apabila terdapat kebutuhan integrasi.

Alur koordinasi pekerjaan:

1. Project Manager menetapkan pembagian tugas dan timeline.
2. Data Engineer menyiapkan dataset untuk Model Engineer.
3. Model Engineer mengembangkan dan mengevaluasi model AI.
4. App / Integration Engineer mengintegrasikan model ke dalam aplikasi Flask.
5. QA & Ethics Officer menguji aplikasi dan memeriksa aspek etika serta privasi.
6. Project Manager mengawasi seluruh proses dan mengoordinasikan penyusunan laporan akhir.

## 6. Ketentuan Kerja Tim

Seluruh anggota kelompok wajib memenuhi ketentuan berikut:

- Memiliki kontribusi commit pada repository GitHub.
- Memiliki kartu pekerjaan pada papan Kanban.
- Mengisi logbook harian sesuai aktivitas yang dilakukan.
- Menyelesaikan tugas sesuai tanggung jawab dan timeline.
- Melaporkan kendala kepada Project Manager.
- Membantu proses integrasi dan penyelesaian proyek apabila diperlukan.
- Memiliki bagian presentasi masing-masing saat presentasi akhir.

Peran dapat dirotasi berdasarkan kesepakatan kelompok, tetapi penanggung jawab setiap luaran harus tetap jelas.

## 7. Target Akhir Tim

Seluruh anggota bertanggung jawab secara bersama-sama untuk menghasilkan:

1. Dataset yang telah disiapkan dan dianalisis.
2. Model klasifikasi risiko stres mahasiswa.
3. Hasil evaluasi dan perbandingan performa model.
4. Aplikasi screening berbasis Flask.
5. Halaman prioritas konselor.
6. Dokumentasi etika, privasi, dan model card.
7. Laporan teknis proyek.
8. Slide presentasi dan video demonstrasi.
9. Repository GitHub yang telah diperbarui dengan tag versi `v1.0`.

## 8. Penutup

Pembagian peran ini menjadi pedoman kerja bagi seluruh anggota Kelompok 2 dalam melaksanakan proyek Klasifikasi Tingkat Risiko Stres Mahasiswa.

Dengan adanya pembagian tanggung jawab yang jelas, diharapkan seluruh pekerjaan dapat berjalan secara terstruktur, terkoordinasi, dan selesai sesuai target yang telah ditentukan.

Setiap anggota diharapkan berkontribusi aktif serta bertanggung jawab terhadap tugas masing-masing demi keberhasilan proyek kelompok.