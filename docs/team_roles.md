# TEAM ROLES – KELOMPOK 2

## 1. Informasi Proyek

| Keterangan     | Detail                                     |
|----------------|--------------------------------------------|
| Nama Proyek    | Klasifikasi Tingkat Risiko Stres Mahasiswa |
| Mata Kuliah    | Artificial Intelligence                    |
| Kelompok       | Kelompok 2                                 |
| Program Studi  | S1 Informatika                             |
| Fakultas       | Teknik                                     |
| Universitas    | Universitas Negeri Padang                  |
| Dosen Pengampu | Dr. Yeka Hendriyani, S.Kom., M.Kom.        |

## 2. Tujuan Pembagian Tugas

Dokumen ini menjelaskan struktur organisasi tim, pembagian peran, tanggung jawab, serta hasil pekerjaan yang harus diselesaikan oleh setiap anggota Kelompok 2 dalam pengembangan proyek Klasifikasi Tingkat Risiko Stres Mahasiswa menggunakan Artificial Intelligence.

Pembagian tugas bertujuan untuk memastikan setiap anggota memiliki tanggung jawab yang jelas, menghindari tumpang tindih pekerjaan, mempermudah koordinasi antaranggota, serta memastikan seluruh tahapan pengembangan proyek berjalan sesuai timeline yang telah ditentukan.

Setiap posisi memiliki penanggung jawab utama yang bertugas menyelesaikan pekerjaan sesuai bidangnya dan berkoordinasi dengan anggota lain pada tahap integrasi.

## 3. Struktur Tim dan Pembagian Peran

Proyek ini dikerjakan oleh delapan mahasiswa yang terbagi ke dalam lima posisi utama.

|No.| Posisi                     | Nama Anggota                                                       |
|---|----------------------------|--------------------------------------------------------------------|
| 1 | Ketua / Project Manager    | Bintang Raissa (25343047)                                          |
| 2 | Data Engineer              | Satria Ilahi (25343032) dan Fisabli Ibram Putra (25343116)         |
| 3 | Model Engineer             | Muhammad Farel Alshadiqi (25343138) dan Alfarez Pratama (25343097) |
| 4 | App / Integration Engineer | Dafa Said Albaihaqi (25343048)                                     |
| 5 | QA & Ethics Officer        | Alif Habib Arrahman (25343098) dan Zalika Naifah Azura (25343161)  |

## 4. Tanggung Jawab dan Rincian Pekerjaan Setiap Posisi

### 4.1 Ketua / Project Manager (PM)

**Penanggung jawab:** Bintang Raissa

Project Manager bertanggung jawab mengatur, mengoordinasikan, mengawasi, dan memastikan seluruh kegiatan proyek berjalan sesuai rencana mulai dari tahap perencanaan hingga penyelesaian.

**Tugas dan tanggung jawab:**

1. Merumuskan kebutuhan, tujuan, dan ruang lingkup proyek bersama seluruh anggota.
2. Menyusun dan memperbarui dokumen Project Charter.
3. Menyusun pembagian tugas dan tanggung jawab setiap anggota.
4. Membuat dan mengelola Kanban Board untuk memantau status pekerjaan.
5. Menentukan prioritas, target, dan deadline setiap pekerjaan.
6. Memastikan setiap anggota menjalankan tugas sesuai tanggung jawabnya.
7. Melakukan pemantauan progres dan evaluasi pekerjaan secara berkala.
8. Mengoordinasikan penyelesaian kendala antaranggota.
9. Mengatur komunikasi dan rapat koordinasi tim.
10. Memastikan setiap anggota mengisi logbook harian.
11. Memastikan seluruh kode, dokumen, dan hasil pekerjaan tersimpan di repository GitHub.
12. Mengoordinasikan penyusunan dokumentasi teknis dan laporan akhir.
13. Memastikan seluruh komponen sistem telah terintegrasi sebelum pengujian akhir.
14. Mengoordinasikan penyusunan slide presentasi dan video demonstrasi.
15. Memastikan seluruh target proyek selesai dan siap dipresentasikan.

**Luaran pekerjaan (Deliverables):**

- `docs/project_charter.md`
- `docs/team_roles.md`
- `docs/desain_sistem.md`
- `docs/rencana_eksperimen.md`
- Kanban Board proyek.
- Jadwal dan laporan perkembangan proyek.
- Rekapitulasi logbook anggota.
- Laporan akhir dan dokumentasi presentasi.

### 4.2 Data Engineer

**Penanggung jawab:** Satria Ilahi dan Fisabli Ibram Putra 

Data Engineer bertanggung jawab menyiapkan, mengumpulkan, mengelola, menganalisis, dan memastikan kualitas dataset yang digunakan dalam proses klasifikasi tingkat risiko stres mahasiswa.

**Tugas dan tanggung jawab:**

1. Mencari dan menyiapkan dataset yang relevan dengan klasifikasi tingkat risiko stres mahasiswa.
2. Menyiapkan data sintetis dan/atau data tambahan melalui kuesioner dengan persetujuan responden.
3. Mengidentifikasi sumber dan karakteristik dataset.
4. Mengumpulkan dan mengelola dataset mentah.
5. Menyusun kamus data (Data Dictionary) yang menjelaskan setiap variabel.
6. Melakukan eksplorasi data (Exploratory Data Analysis).
7. Memeriksa distribusi dan keseimbangan setiap kelas risiko stres.
8. Memeriksa data kosong, duplikat, dan nilai yang tidak valid.
9. Melakukan pembersihan data (Data Cleaning).
10. Melakukan transformasi data sesuai kebutuhan model.
11. Menghapus informasi identitas pribadi responden.
12. Memastikan dataset yang digunakan sesuai dengan kebutuhan klasifikasi multi-kelas.
13. Menyiapkan dataset hasil preprocessing untuk Model Engineer.
14. Mendokumentasikan seluruh tahapan pengolahan data.

**Luaran pekerjaan (Deliverables):**

- `dataset/raw/` – Dataset mentah.
- `dataset/processed/` – Dataset yang telah dibersihkan.
- `notebooks/eksplorasi_data.ipynb`
- `src/preprocessing.py`
- `docs/data_dictionary.md`
- Dokumentasi hasil EDA dan preprocessing.

### 4.3 Model Engineer

**Penanggung jawab:** Muhammad Farel Alshadiqi dan Alfarez Pratama

Model Engineer bertanggung jawab mengembangkan, melatih, mengoptimalkan, dan mengevaluasi model Machine Learning untuk mengklasifikasikan tingkat risiko stres mahasiswa ke dalam tiga kategori, yaitu rendah, sedang, dan tinggi.

**Tugas dan tanggung jawab:**

1. Menganalisis dataset hasil preprocessing dari Data Engineer.
2. Menentukan fitur input dan variabel target klasifikasi.
3. Mengembangkan model klasifikasi multi-kelas.
4. Membuat model baseline menggunakan Dummy Classifier.
5. Mengembangkan model Logistic Regression.
6. Mengembangkan model Random Forest.
7. Mengembangkan model Multi-Layer Perceptron (MLP).
8. Menggunakan StandardScaler dalam Pipeline sesuai kebutuhan algoritma.
9. Melakukan evaluasi menggunakan 5-Fold Cross Validation.
10. Menghitung Macro F1-Score sebagai metrik evaluasi utama.
11. Menghitung Recall khusus kelas risiko tinggi.
12. Membuat Confusion Matrix berukuran 3×3.
13. Membuat Classification Report.
14. Melakukan perbaikan model menggunakan class weight dan GridSearchCV.
15. Menganalisis kesalahan klasifikasi, khususnya kondisi ketika mahasiswa dengan risiko tinggi diprediksi sebagai risiko rendah.
16. Mengembangkan aturan keputusan untuk membantu memprioritaskan kelas risiko tinggi.
17. Membandingkan hasil performa setiap algoritma.
18. Menentukan model terbaik berdasarkan hasil evaluasi dan kebutuhan sistem.
19. Menyimpan model terbaik agar dapat diintegrasikan ke aplikasi Flask.
20. Menyerahkan model beserta dokumentasi penggunaan kepada App / Integration Engineer.

**Luaran pekerjaan (Deliverables):**

- `notebooks/eksperimen_model.ipynb`
- `src/train_model.py`
- `src/evaluasi.py`
- `models/model_stres.joblib`
- Confusion Matrix 3×3.
- Classification Report.
- Tabel perbandingan algoritma.
- Dokumentasi hasil eksperimen dan evaluasi model.

### 4.4 App / Integration Engineer

**Penanggung jawab:** Dafa Said Albaihaqi

App / Integration Engineer bertanggung jawab mengembangkan aplikasi berbasis Flask serta mengintegrasikan model Machine Learning agar dapat digunakan untuk melakukan screening tingkat risiko stres mahasiswa.

**Tugas dan tanggung jawab:**

1. Menyiapkan lingkungan pengembangan aplikasi berbasis Python dan Flask.
2. Membuat struktur aplikasi dan halaman antarmuka.
3. Membuat form kuesioner untuk memasukkan jawaban mahasiswa.
4. Menyesuaikan variabel input aplikasi dengan fitur yang digunakan oleh model.
5. Mengembangkan endpoint Flask POST `/screening`.
6. Mengintegrasikan model Machine Learning yang telah diserahkan Model Engineer.
7. Mengolah input pengguna ke dalam format yang sesuai dengan model.
8. Menampilkan kategori risiko hasil prediksi.
9. Menampilkan tiga probabilitas hasil prediksi untuk kategori rendah, sedang, dan tinggi.
10. Menampilkan pesan rujukan dan informasi bahwa hasil prediksi bukan diagnosis medis.
11. Membuat halaman konselor `/prioritas`.
12. Menampilkan daftar ID responden dengan risiko tinggi tanpa menampilkan identitas pribadi.
13. Mengintegrasikan database SQLite untuk pencatatan log tanpa data identitas.
14. Memastikan akses halaman prioritas hanya tersedia bagi konselor yang berwenang melalui mekanisme autentikasi dan otorisasi.
15. Melakukan penanganan kesalahan input dan error aplikasi.
16. Memastikan aplikasi dapat berjalan sesuai rancangan sistem.
17. Mendokumentasikan cara menjalankan dan menggunakan aplikasi.

**Luaran pekerjaan (Deliverables):**

- `app/app.py`
- `app/templates/`
- `app/static/`
- Integrasi model ke dalam aplikasi Flask.
- Database SQLite.
- Halaman screening mahasiswa.
- Halaman prioritas konselor.
- Dokumentasi penggunaan aplikasi.
- Screenshot hasil implementasi.

### 4.5 QA & Ethics Officer

**Penanggung jawab:** Alif Habib Arrahman dan Zalika Naifah Azura

QA & Ethics Officer bertanggung jawab memastikan kualitas sistem, melakukan pengujian aplikasi, serta memeriksa penerapan prinsip etika, keamanan, keadilan, dan perlindungan data pribadi dalam proyek.

**Tugas dan tanggung jawab:**

1. Menyusun lembar persetujuan responden apabila menggunakan kuesioner tambahan.
2. Memastikan dataset tidak memuat nama, NIM, atau informasi identitas pribadi yang tidak diperlukan.
3. Melakukan kajian terhadap UU No. 27 Tahun 2022 tentang Perlindungan Data Pribadi (UU PDP).
4. Memeriksa keamanan pengelolaan dan penyimpanan data.
5. Melakukan audit fairness berdasarkan jenis kelamin apabila data dan ukuran sampel memungkinkan.
6. Membandingkan Recall kelas risiko tinggi antara mahasiswa laki-laki dan perempuan.
7. Menyusun Model Card yang menjelaskan karakteristik, tujuan, performa, dan keterbatasan model.
8. Menyiapkan skenario dan prosedur pengujian aplikasi.
9. Melaksanakan enam skenario pengujian sesuai panduan proyek.
10. Menguji validasi form dan kesesuaian input.
11. Memeriksa keamanan pencatatan log pada SQLite.
12. Memastikan data identitas tidak ikut tersimpan dalam log.
13. Menguji pembatasan akses halaman prioritas konselor.
14. Memastikan hasil sistem tidak digunakan sebagai alat diagnosis medis.
15. Memeriksa penyajian pesan rujukan bagi responden dengan risiko tinggi.
16. Mencatat bug dan menyampaikan hasil pengujian kepada App Engineer.
17. Melakukan pengujian ulang setelah perbaikan.
18. Mendokumentasikan hasil pengujian dan audit etika.

**Pembagian fokus internal:**

- Alif Habib Arrahman: Pengujian fungsional aplikasi, validasi input, pengujian endpoint, keamanan log, dan pengujian akses.
- Zalika Naifah Azura: Audit etika, privasi data, kajian UU PDP, audit fairness, dan penyusunan Model Card.

Kedua anggota bertanggung jawab melakukan review hasil pengujian dan audit secara bersama-sama.

**Luaran pekerjaan (Deliverables):**

- `testing/test_plan.md`
- `testing/test_cases.md`
- `testing/bug_report.md`
- `docs/model_card.md`
- Dokumentasi audit etika dan privasi.
- Dokumentasi hasil pengujian.
- Bukti screenshot pengujian.

## 5. Koordinasi Antaranggota

Koordinasi dilakukan berdasarkan alur ketergantungan pekerjaan agar setiap bagian dapat diselesaikan secara bertahap dan terintegrasi.

**Alur koordinasi proyek:**

1. Project Manager menetapkan pembagian tugas, target, timeline, dan prioritas pekerjaan.
2. Data Engineer mengumpulkan, menganalisis, dan mempersiapkan dataset.
3. Data Engineer menyerahkan dataset hasil preprocessing kepada Model Engineer.
4. Model Engineer mengembangkan, melatih, dan mengevaluasi model klasifikasi.
5. Model Engineer menyerahkan model terbaik dan dokumentasi teknis kepada App / Integration Engineer.
6. App / Integration Engineer mengintegrasikan model ke aplikasi Flask.
7. QA & Ethics Officer melakukan pengujian aplikasi dan pemeriksaan etika serta privasi.
8. App Engineer memperbaiki kesalahan berdasarkan temuan pengujian.
9. QA & Ethics Officer melakukan pengujian ulang terhadap hasil perbaikan.
10. Project Manager memeriksa seluruh luaran, mengoordinasikan laporan akhir, dan mempersiapkan presentasi.

Setiap penyerahan pekerjaan harus disertai file hasil, dokumentasi singkat, serta informasi mengenai status pekerjaan.

## 6. Ketentuan Kerja Tim

Seluruh anggota Kelompok 2 wajib memenuhi ketentuan berikut:

1. Memiliki kontribusi pekerjaan yang dapat dibuktikan melalui commit pada repository GitHub.
2. Memiliki kartu tugas pada Kanban Board sesuai tanggung jawab masing-masing.
3. Mengisi logbook harian berdasarkan aktivitas yang benar-benar dilakukan.
4. Menyelesaikan pekerjaan sesuai target dan deadline.
5. Melaporkan kendala kepada Project Manager.
6. Melakukan koordinasi apabila pekerjaan memiliki ketergantungan dengan anggota lain.
7. Menyimpan hasil pekerjaan pada folder repository yang telah ditentukan.
8. Melakukan pemeriksaan terhadap hasil pekerjaan sebelum diserahkan.
9. Membantu proses integrasi dan penyelesaian proyek apabila diperlukan.
10. Memiliki bagian presentasi masing-masing pada presentasi akhir.

### 6.1 Standar Status Pekerjaan

Status pekerjaan pada Kanban Board menggunakan ketentuan berikut:

| Status      | Keterangan                                        |
|-------------|---------------------------------------------------|
| To Do       | Pekerjaan belum dimulai.                          |
| In Progress | Pekerjaan sedang dikerjakan.                      |
| Done        | Pekerjaan telah diperiksa dan dinyatakan selesai. |

### 6.2 Standar Penyerahan Pekerjaan

Setiap pekerjaan dinyatakan selesai apabila:

- File atau kode hasil pekerjaan telah dibuat.
- Hasil pekerjaan telah diuji atau diperiksa.
- File telah dimasukkan ke repository GitHub.
- Kartu Kanban telah diperbarui.
- Logbook telah diisi.
- Dokumentasi dan bukti hasil tersedia apabila diperlukan.
- Hasil pekerjaan telah diperiksa oleh penanggung jawab terkait.

## 7. Target Akhir Tim

Seluruh anggota bertanggung jawab secara bersama-sama untuk menghasilkan luaran proyek berikut:

1. Dataset yang telah dikumpulkan, dibersihkan, dan dianalisis.
2. Data Dictionary dan dokumentasi preprocessing.
3. Model klasifikasi risiko stres mahasiswa dengan tiga kategori.
4. Model baseline dan perbandingan algoritma Machine Learning.
5. Hasil evaluasi model menggunakan metrik yang telah ditentukan.
6. Aplikasi screening berbasis Flask.
7. Endpoint POST `/screening`.
8. Halaman prioritas konselor `/prioritas`.
9. Database SQLite untuk pencatatan log yang aman.
10. Dokumentasi etika, privasi, fairness, dan Model Card.
11. Dokumen pengujian aplikasi dan hasil perbaikan.
12. Laporan teknis proyek.
13. Slide presentasi dan video demonstrasi.
14. Repository GitHub yang telah diperbarui dan diberi tag versi `v1.0`.

## 8. Penutup

Dokumen Team Roles ini menjadi pedoman resmi pembagian peran, tanggung jawab, dan koordinasi seluruh anggota Kelompok 2 dalam mengembangkan proyek Klasifikasi Tingkat Risiko Stres Mahasiswa.

Setiap anggota diharapkan menjalankan tanggung jawab sesuai posisi yang telah ditentukan, menyelesaikan pekerjaan berdasarkan target yang disepakati, serta berkontribusi aktif dalam proses pengembangan dan integrasi sistem.

Project Manager bertugas memastikan seluruh proses berjalan terkoordinasi, sedangkan setiap penanggung jawab posisi bertanggung jawab terhadap kualitas dan penyelesaian luaran pekerjaannya.

Dengan pembagian tugas yang jelas, komunikasi yang baik, dan kerja sama seluruh anggota, proyek diharapkan dapat diselesaikan secara terstruktur, terdokumentasi, dan sesuai dengan target yang telah ditentukan.