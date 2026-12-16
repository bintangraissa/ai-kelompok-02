-- Skema Database SQLite - Klasifikasi Tingkat Risiko Stres Mahasiswa
-- Kelompok 2 - S1 Informatika, Universitas Negeri Padang
-- Data Engineer: Satria Ilahi (NIM 25343032) & Fisabli Ibram Putra (NIM 25343116)

PRAGMA foreign_keys = ON;

-- Tabel log hasil screening (tanpa menyimpan Nama dan NIM sesuai kebijakan privasi)
CREATE TABLE IF NOT EXISTS screening_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    respondent_id TEXT NOT NULL UNIQUE,
    waktu_input DATETIME DEFAULT CURRENT_TIMESTAMP,
    jenis_kelamin TEXT CHECK (jenis_kelamin IN ('Laki-laki', 'Perempuan')),
    semester INTEGER NOT NULL CHECK (semester BETWEEN 1 AND 14),
    beban_sks INTEGER NOT NULL CHECK (beban_sks BETWEEN 1 AND 24),
    jam_tidur REAL NOT NULL CHECK (jam_tidur BETWEEN 0.0 AND 24.0),
    jam_kerja REAL NOT NULL CHECK (jam_kerja BETWEEN 0.0 AND 24.0),
    jam_layar REAL NOT NULL CHECK (jam_layar BETWEEN 0.0 AND 24.0),
    olahraga_per_minggu INTEGER NOT NULL CHECK (olahraga_per_minggu BETWEEN 0 AND 14),
    dukungan_sosial INTEGER NOT NULL CHECK (dukungan_sosial BETWEEN 1 AND 5),
    ipk REAL NOT NULL CHECK (ipk BETWEEN 0.00 AND 4.00),
    prediksi_risiko TEXT NOT NULL CHECK (prediksi_risiko IN ('Rendah', 'Sedang', 'Tinggi')),
    prob_rendah REAL NOT NULL,
    prob_sedang REAL NOT NULL,
    prob_tinggi REAL NOT NULL,
    status_tindak_lanjut TEXT DEFAULT 'Menunggu Tinjauan'
);

-- Indeks untuk mempercepat query halaman prioritas konselor (/prioritas)
CREATE INDEX IF NOT EXISTS idx_prediksi_risiko ON screening_logs (prediksi_risiko, prob_tinggi DESC);
