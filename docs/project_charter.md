# PROJECT CHARTER
## KLASIFIKASI TINGKAT RISIKO STRES MAHASISWA

### 1. IDENTITAS PROYEK

| Komponen        | Keterangan                                 |
|-----------------|--------------------------------------------|
| Nama Proyek     | Klasifikasi Tingkat Risiko Stres Mahasiswa |
| Nomor Proyek    | AI-KEL-02-2026                             |
| Kelompok        | Kelompok 2                                 |
| Mata Kuliah     | Artificial Intelligence                    |
| Program Studi   | S1 Informatika                             |
| Fakultas        | Teknik                                     |
| Universitas     | Universitas Negeri Padang                  |
| Project Manager | [Nama Ketua Kelompok]                      |
| Tanggal Mulai   | 4 Desember 2026                            |
| Tanggal Selesai | 18 Desember 2026                           |
| Durasi          | 15 hari kalender                           |

---

### 2. LATAR BELAKANG

Stres merupakan salah satu permasalahan yang dapat dialami mahasiswa selama menjalani kegiatan perkuliahan. Beban akademik, jumlah SKS, kurangnya waktu tidur, aktivitas pekerjaan, penggunaan perangkat digital, serta faktor lingkungan sosial dapat berkaitan dengan kondisi stres mahasiswa.

Konselor kampus memiliki peran penting dalam memberikan dukungan kepada mahasiswa. Namun, diperlukan suatu sistem pendukung yang dapat membantu mengidentifikasi dan memprioritaskan mahasiswa yang perlu ditawari layanan konseling.

Oleh karena itu, kelompok kami mengembangkan sistem berbasis Artificial Intelligence untuk mengklasifikasikan tingkat risiko stres mahasiswa ke dalam tiga kategori, yaitu rendah, sedang, dan tinggi.

Sistem ini menggunakan algoritma Machine Learning untuk mengolah data kuesioner mahasiswa dan menghasilkan prediksi kategori risiko. Hasil tersebut diharapkan dapat membantu konselor dalam menentukan prioritas pemberian layanan konseling.

Sistem ini bukan alat diagnosis medis maupun psikologis. Hasil prediksi hanya digunakan sebagai informasi pendukung dan tetap memerlukan peninjauan oleh konselor.

---

### 3. TUJUAN PROYEK

Tujuan proyek ini adalah:

1. Mengembangkan sistem klasifikasi tingkat risiko stres mahasiswa.
2. Mengolah data kuesioner mahasiswa menggunakan Python.
3. Menerapkan beberapa algoritma Machine Learning untuk klasifikasi.
4. Membandingkan performa algoritma berdasarkan hasil evaluasi.
5. Menentukan model terbaik berdasarkan metrik evaluasi.
6. Mengembangkan aplikasi berbasis Flask untuk menampilkan hasil klasifikasi.
7. Membantu konselor memprioritaskan mahasiswa yang perlu ditawari konseling.
8. Memperhatikan aspek privasi, keamanan data, dan keadilan model.

---

### 4. RUANG LINGKUP PROYEK

#### 4.1 Ruang Lingkup Pekerjaan

Pekerjaan yang dilakukan dalam proyek ini meliputi:

1. Menyiapkan dataset kuesioner stres mahasiswa.
2. Melakukan eksplorasi dan analisis data.
3. Melakukan preprocessing dan pembersihan data.
4. Membuat model klasifikasi menggunakan:
   - Dummy Classifier.
   - Logistic Regression.
   - Random Forest.
   - Multi-Layer Perceptron (MLP).
5. Melakukan pelatihan dan evaluasi model.
6. Membandingkan hasil model menggunakan Macro F1, Recall, dan Confusion Matrix.
7. Melakukan optimasi model.
8. Membuat aplikasi menggunakan Flask.
9. Mengintegrasikan model Machine Learning dengan aplikasi.
10. Melakukan pengujian sistem.
11. Menyusun dokumentasi dan laporan akhir.

#### 4.2 Batasan Proyek

1. Sistem hanya mengklasifikasikan risiko stres menjadi rendah, sedang, dan tinggi.
2. Sistem tidak memberikan diagnosis medis atau psikologis.
3. Sistem tidak menggantikan peran konselor.
4. Sistem tidak menggunakan nama dan NIM sebagai fitur prediksi.
5. Data responden hanya digunakan untuk kepentingan proyek.
6. Hasil prediksi tidak boleh digunakan untuk memberikan sanksi akademik.

---

### 5. METODOLOGI DAN TEKNOLOGI

#### 5.1 Metodologi

Tahapan pengerjaan proyek:

1. Pengumpulan dan persiapan dataset.
2. Eksplorasi data.
3. Preprocessing data.
4. Pembagian data training dan testing.
5. Pelatihan model Machine Learning.
6. Evaluasi dan perbandingan model.
7. Optimasi model.
8. Integrasi model ke aplikasi Flask.
9. Pengujian aplikasi.
10. Penyusunan laporan dan presentasi.

#### 5.2 Teknologi yang Digunakan

| Teknologi        | Fungsi                          |
|------------------|---------------------------------|
| Python           | Bahasa pemrograman utama        |
| Pandas           | Pengolahan dataset              |
| NumPy            | Pengolahan data numerik         |
| Scikit-learn     | Pembuatan dan evaluasi model    |
| Flask            | Pengembangan aplikasi web       |
| SQLite           | Penyimpanan log aplikasi        |
| HTML dan CSS     | Antarmuka aplikasi              |
| GitHub           | Pengelolaan kode dan kolaborasi |
| Jupyter Notebook | Eksplorasi dan eksperimen data  |

---

### 6. STRUKTUR ORGANISASI DAN PEMBAGIAN TUGAS

Proyek dikerjakan oleh lima anggota Kelompok 2.

|No | Posisi               | Tanggung Jawab 
|---|----------------------|-------------------------------------------------------------------------------------------------------------
| 1 | Project Manager (PM) | Mengatur perencanaan, membagi tugas, mengoordinasikan anggota, membuat Project Charter, mengelola repository, Kanban, logbook, dan laporan akhir. 
| 2 | Data Engineer        | Menyiapkan dataset, membuat kamus data, melakukan eksplorasi, preprocessing, dan anonimisasi data. 
| 3 | Model Engineer       | Membuat model klasifikasi, melakukan training, evaluasi, perbandingan algoritma, dan optimasi model. 
| 4 | Integration Engineer | Membuat aplikasi Flask, form kuesioner, integrasi model, halaman hasil, dan halaman prioritas konselor.
| 5 | QA & Ethics Officer  | Melakukan pengujian aplikasi, audit fairness, pemeriksaan privasi, dan dokumentasi etika. 

Nama anggota:

1. Project Manager    : [Bintang Raissa NIM 25343047]
2. Data Engineer      : [Satria Ilahi NIM 25343032 dan Fisabli Ibram Putra NIM 25343116]
3. Model Engineer     : [Muhammad Farel Alshadiqi NIM 25343138 dan Alfarez Pratama NIM 25343097]
4. App Engineer       : [Dafa Said Albaihaqi NIM 25343048]
5. QA & Ethics Officer: [Alif Habib Arrahman NIM 25343098 dan Zalika Naifah Azura NIM 25343161]

---

### 7. TARGET DAN INDIKATOR KEBERHASILAN

Keberhasilan proyek diukur melalui beberapa indikator berikut:

| Indikator                            | Target Minimal                               |
|--------------------------------------|----------------------------------------------|
| Macro F1                             | >= 0,65                                      |
| Recall kelas tinggi                  | >= 0,75                                      |
| Kasus kelas tinggi diprediksi rendah | Maksimal 3                                   |
| Pengujian aplikasi                   | Minimal 4 dari 6 skenario berhasil           |
| Integrasi model                      | Model berhasil digunakan pada aplikasi Flask |
| Dokumentasi                          | Seluruh dokumen proyek tersedia              |

Target tersebut merupakan sasaran evaluasi, bukan hasil yang sudah dicapai. Hasil aktual akan dicantumkan setelah eksperimen dilakukan.

---

### 8. JADWAL PELAKSANAAN PROYEK

Proyek dilaksanakan selama 15 hari kalender, mulai 4 Desember sampai 18 Desember 2026.

| Tanggal     | Kegiatan                                                           | Penanggung Jawab     |
|-------------|--------------------------------------------------------------------|----------------------|
| 4 Desember  | Kick-off, pembagian tugas, dan finalisasi Project Charter          | PM dan semua anggota |
| 5 Desember  | Pembuatan repository, struktur folder, Kanban, dan logbook         | PM                   |
| 6 Desember  | Persiapan dataset dan kamus data                                   | Data Engineer        |
| 7 Desember  | Eksplorasi dan preprocessing data                                  | Data Engineer        |
| 8 Desember  | Pelatihan awal model klasifikasi                                   | Model Engineer       |
| 9 Desember  | Evaluasi model dan Confusion Matrix                                | Model Engineer       |
| 10 Desember | Perbandingan algoritma dan optimasi model                          | Model Engineer       |
| 11 Desember | Pengembangan aplikasi Flask                                        | App Engineer         |
| 12 Desember | Integrasi model dengan aplikasi                                    | App Engineer         |
| 13 Desember | Pengujian fungsi aplikasi                                          | QA & Ethics Officer  |
| 14 Desember | Audit fairness dan pemeriksaan etika                               | QA & Ethics Officer  |
| 15 Desember | Perbaikan model dan aplikasi berdasarkan pengujian                 | Semua anggota        |
| 16 Desember | Penyusunan laporan teknis dan dokumentasi                          | PM dan semua anggota |
| 17 Desember | Finalisasi laporan, slide, video demo, dan gladi presentasi        | Semua anggota        |
| 18 Desember | Presentasi akhir, pengumpulan proyek, refleksi dan peer assessment | Semua anggota        |

---

### 9. LUARAN PROYEK

Luaran yang dihasilkan selama pelaksanaan proyek meliputi:

|Kode| Luaran                       | Keterangan                                                 |
|----|------------------------------|-----------------------------=====--------------------------|
| L1 | Project Charter              | Dokumen perencanaan proyek.                                |
| L2 | Dokumen Desain Sistem        | Penjelasan arsitektur dan rancangan sistem.                |
| L3 | Kanban dan Logbook           | Catatan pembagian tugas dan aktivitas anggota.             |
| L4 | Hasil Eksperimen Model       | Hasil training, evaluasi, dan Confusion Matrix.            |
| L5 | Demo dan Kajian Etika        | Aplikasi internal, audit fairness, dan model card.         |
| L6 | Laporan Akhir                | Laporan teknis, slide, video demo, README, dan repository. |
| L7 | Refleksi dan Peer Assessment | Evaluasi kontribusi masing-masing anggota.                 |

---

### 10. RISIKO DAN STRATEGI PENANGANAN

| Risiko                                | Dampak                                 | Penanganan                                       |
|---------------------------------------|----------------------------------------|--------------------------------------------------|
| Dataset tidak lengkap                 | Model sulit dilatih                    | Memeriksa dan membersihkan data.                 |
| Performa model rendah                 | Prediksi kurang optimal                | Melakukan optimasi dan evaluasi ulang.           |
| Integrasi aplikasi gagal              | Aplikasi tidak berjalan                | Melakukan pengujian bertahap.                    |
| Anggota terlambat menyelesaikan tugas | Jadwal terganggu                       | Pemantauan Kanban dan koordinasi rutin.          |
| Kebocoran data pribadi                | Pelanggaran privasi                    | Membatasi akses dan menghapus identitas pribadi. |
| Ketidaksesuaian hasil model           | Hasil prediksi kurang dapat diandalkan | Melakukan pengujian dan pemeriksaan hasil.       |

---

### 11. ETIKA DAN PRIVASI

Pelaksanaan proyek memperhatikan prinsip-prinsip berikut:

1. Tidak mengumpulkan nama dan NIM responden.
2. Menggunakan ID responden anonim.
3. Meminta persetujuan responden apabila menggunakan data kuesioner tambahan.
4. Menjaga kerahasiaan dan keamanan dataset.
5. Membatasi akses hasil prediksi kepada pihak yang berwenang.
6. Tidak menggunakan jenis kelamin sebagai fitur prediksi jika ditetapkan sebagai variabel audit fairness.
7. Menampilkan keterangan bahwa hasil klasifikasi bukan diagnosis.
8. Tidak menggunakan hasil klasifikasi untuk memberikan sanksi akademik.
9. Memperhatikan ketentuan Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi.

---

### 12. MEKANISME KOORDINASI

Project Manager bertanggung jawab mengoordinasikan seluruh anggota melalui mekanisme berikut:

1. Mengadakan koordinasi secara berkala.
2. Memantau perkembangan pekerjaan melalui GitHub Projects atau Kanban.
3. Memastikan setiap anggota mengisi logbook harian.
4. Memastikan kode dan dokumen disimpan di repository GitHub.
5. Memeriksa hasil pekerjaan setiap anggota.
6. Mengidentifikasi dan membantu menyelesaikan kendala.
7. Memastikan setiap luaran selesai sesuai jadwal.
8. Mengatur persiapan demonstrasi dan presentasi akhir.

---

### 13. PERSETUJUAN PROYEK

Project Charter ini dibuat sebagai pedoman pelaksanaan proyek Kelompok 2 dalam mata kuliah Artificial Intelligence.

Dengan adanya dokumen ini, seluruh anggota diharapkan memahami tujuan, ruang lingkup, pembagian tanggung jawab, jadwal, dan target keberhasilan proyek.

Seluruh anggota bertanggung jawab menjalankan tugas sesuai kesepakatan dan berkontribusi dalam penyelesaian proyek.

Padang, 4 Desember 2026

| Mengetahui                     | Menyetujui                     |
|--------------------------------|--------------------------------|
| Dosen Pengampu                 | Project Manager                |
|                                |                                |
|                                |                                |
| (............................) | (............................) |

### 14. RIWAYAT DOKUMEN

|Versi| Tanggal          | Keterangan                                  |
|-----|-------------- ---|---------------------------------------------|
| 1.0 | 4 Desember 2026  | Pembuatan awal Project Charter              |
| 1.1 | [Tanggal revisi] | Pembaruan apabila terdapat perubahan proyek |
