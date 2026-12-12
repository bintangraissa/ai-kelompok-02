import os
import re
import sqlite3
import uuid
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "stres_kampus.db"
MODEL_PATH = BASE_DIR / "models" / "model_stres.joblib"

FITUR_MODEL = [
    "semester",
    "beban_sks",
    "jam_tidur",
    "jam_kerja",
    "jam_layar",
    "olahraga_per_minggu",
    "dukungan_sosial",
    "ipk",
]

# Aturan rentang validasi input sesuai kamus data & skenario uji
ATURAN_VALIDASI = {
    "semester": {"label": "Semester", "tipe": int, "min": 1, "max": 8},
    "beban_sks": {"label": "Beban SKS", "tipe": int, "min": 12, "max": 24},
    "jam_tidur": {"label": "Rata-rata Jam Tidur/Hari", "tipe": float, "min": 0.0, "max": 24.0},
    "jam_kerja": {"label": "Jam Kerja Paruh Waktu/Minggu", "tipe": float, "min": 0.0, "max": 60.0},
    "jam_layar": {"label": "Jam di Depan Layar/Hari", "tipe": float, "min": 0.0, "max": 24.0},
    "olahraga_per_minggu": {"label": "Hari Olahraga/Minggu", "tipe": int, "min": 0, "max": 7},
    "dukungan_sosial": {"label": "Dukungan Sosial (1-5)", "tipe": int, "min": 1, "max": 5},
    "ipk": {"label": "IPK Terakhir", "tipe": float, "min": 0.0, "max": 4.0},
}

app = Flask(__name__)



# 1. MANAJEMEN DATABASE SQLITE (TANPA IDENTITAS)
def get_db_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS riwayat_prediksi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                waktu_prediksi DATETIME NOT NULL,
                kode_anonim TEXT NOT NULL,
                hasil_prediksi TEXT NOT NULL,
                prob_rendah REAL NOT NULL,
                prob_sedang REAL NOT NULL,
                prob_tinggi REAL NOT NULL
            )
            """
        )
        conn.commit()


def simpan_riwayat(kode_anonim: str, hasil: str, probs: dict):
    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with get_db_connection() as conn:
        conn.execute(
            """
            INSERT INTO riwayat_prediksi
            (waktu_prediksi, kode_anonim, hasil_prediksi, prob_rendah, prob_sedang, prob_tinggi)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                waktu_sekarang,
                kode_anonim,
                hasil,
                round(probs.get("rendah", 0.0), 4),
                round(probs.get("sedang", 0.0), 4),
                round(probs.get("tinggi", 0.0), 4),
            ),
        )
        conn.commit()




def buat_artefak_fallback():
    """Membangkitkan model baseline sementara otomatis jika .joblib belum ada."""
    rng = np.random.default_rng(2)
    n = 800
    semester = rng.integers(1, 9, n)
    beban_sks = rng.integers(12, 25, n)
    jam_tidur = rng.normal(6.5, 1.2, n).clip(3, 10).round(1)
    jam_kerja = rng.choice([0, 0, 0, 8, 16, 24], n)
    jam_layar = rng.normal(7, 2.5, n).clip(1, 16).round(1)
    olahraga = rng.integers(0, 6, n)
    dukungan = rng.integers(1, 6, n)
    ipk = rng.normal(3.2, 0.4, n).clip(1.5, 4).round(2)

    skor = (
        0.18 * (beban_sks - 18)
        - 0.8 * (jam_tidur - 6.5)
        + 0.05 * jam_kerja
        + 0.12 * (jam_layar - 7)
        - 0.25 * (olahraga - 2)
        - 0.45 * (dukungan - 3)
        - 0.8 * (ipk - 3.2)
        + rng.normal(0, 0.9, n)
    )
    risiko = np.select([skor > 1.9, skor > 0.1], ["tinggi", "sedang"], "rendah")
    df = pd.DataFrame(
        {
            "semester": semester,
            "beban_sks": beban_sks,
            "jam_tidur": jam_tidur,
            "jam_kerja": jam_kerja,
            "jam_layar": jam_layar,
            "olahraga_per_minggu": olahraga,
            "dukungan_sosial": dukungan,
            "ipk": ipk,
        }
    )

    pipeline = make_pipeline(
        StandardScaler(),
        LogisticRegression(class_weight="balanced", max_iter=1000, random_state=42),
    )
    pipeline.fit(df[FITUR_MODEL], risiko)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    artefak = {
        "pipeline": pipeline,
        "features": FITUR_MODEL,
        "threshold_tinggi": 0.40,
        "is_temporary": True,
        "version": "v0.1-sementara-auto",
    }
    joblib.dump(artefak, MODEL_PATH)
    return artefak


def muat_model():
    """Memuat model dari joblib; mendukung format dict maupun Pipeline langsung."""
    if not MODEL_PATH.exists():
        return buat_artefak_fallback()

    loaded = joblib.load(MODEL_PATH)
    if isinstance(loaded, dict):
        return {
            "pipeline": loaded["pipeline"],
            "features": loaded.get("features", FITUR_MODEL),
            "threshold_tinggi": float(loaded.get("threshold_tinggi", 0.40)),
            "is_temporary": bool(loaded.get("is_temporary", False)),
            "version": loaded.get("version", "v1.0-final"),
        }

    return {
        "pipeline": loaded,
        "features": FITUR_MODEL,
        "threshold_tinggi": 0.40,
        "is_temporary": False,
        "version": "v1.0-final-pipeline",
    }


MODEL_BUNDLE = muat_model()



# 3. VALIDASI INPUT & LOGIKA PREDIKSI
def validasi_dan_parsing(raw_data: dict):
    errors = []
    fitur_bersih = {}

    persetujuan = str(raw_data.get("persetujuan", "")).lower()
    if persetujuan not in {"on", "true", "1", "ya", "setuju"}:
        errors.append("Lembar persetujuan penggunaan data anonim wajib dicentang.")

    kode_anonim = str(raw_data.get("kode_anonim", "")).strip()
    if not kode_anonim:
        kode_anonim = f"R-{uuid.uuid4().hex[:6].upper()}"
    elif re.fullmatch(r"\d{7,15}", kode_anonim):
        errors.append("Jangan masukkan NIM. Gunakan kode acak/alias non-identitas (misal: R-1024).")

    # Validasi 8 fitur numerik
    for nama_kolom, aturan in ATURAN_VALIDASI.items():
        nilai_str = str(raw_data.get(nama_kolom, "")).strip()
        if nilai_str == "":
            errors.append(f"Field '{aturan['label']}' ({nama_kolom}) wajib diisi.")
            continue

        try:
            nilai = aturan["tipe"](float(nilai_str)) if aturan["tipe"] is int else float(nilai_str)
            if aturan["tipe"] is int and not float(nilai_str).is_integer():
                errors.append(f"Field '{aturan['label']}' harus berupa bilangan bulat.")
                continue
        except ValueError:
            errors.append(f"Field '{aturan['label']}' harus berupa angka yang valid.")
            continue

        if nilai < aturan["min"] or nilai > aturan["max"]:
            errors.append(
                f"Nilai '{aturan['label']}' ({nilai}) di luar rentang wajar ({aturan['min']} - {aturan['max']})."
            )
            continue

        fitur_bersih[nama_kolom] = nilai

    return kode_anonim, fitur_bersih, errors


def jalankan_prediksi(fitur_bersih: dict):
    pipeline = MODEL_BUNDLE["pipeline"]
    urutan_fitur = MODEL_BUNDLE["features"]
    ambang_tinggi = MODEL_BUNDLE["threshold_tinggi"]

    df_input = pd.DataFrame([[fitur_bersih[col] for col in urutan_fitur]], columns=urutan_fitur)
    kelas_model = list(pipeline.classes_)
    prob_array = pipeline.predict_proba(df_input)[0]

    probs = {str(kelas): float(prob) for kelas, prob in zip(kelas_model, prob_array)}
    for k in ("rendah", "sedang", "tinggi"):
        probs.setdefault(k, 0.0)

    if probs["tinggi"] >= ambang_tinggi:
        kategori = "tinggi"
    else:
        kategori = str(pipeline.predict(df_input)[0])

    return kategori, probs


def siapkan_rekomendasi(kategori: str):
    panduan = {
        "tinggi": {
            "judul": "Risiko Tinggi",
            "badge": "danger",
            "ringkasan": (
                "Pola beban akademik, waktu istirahat, dan dukungan sosial saat ini menunjukkan "
                "indikasi beban stres tinggi yang perlu segera mendapat perhatian."
            ),
            "tindak_lanjut": [
                "Segera jadwalkan sesi konsultasi dengan Konselor Unit Layanan Konseling / Klinik Kampus.",
                "Diskusikan penyesuaian beban aktivitas harian dan strategi manajemen waktu bersama konselor.",
                "Simpan kode anonim Anda untuk mempermudah tindak lanjut layanan dukungan mahasiswa (opsional, Anda berhak menolak).",
            ],
        },
        "sedang": {
            "judul": "Risiko Sedang",
            "badge": "warning",
            "ringkasan": (
                "Terdapat beberapa indikator tekanan gaya hidup atau akademik yang berada pada tingkat menengah "
                "dan berpotensi meningkat bila tidak dikelola."
            ),
            "tindak_lanjut": [
                "Pertimbangkan konsultasi dengan konselor kampus apabila keluhan berlanjut.",
                "Lakukan pemantauan kondisi tidur, waktu layar, dan beban tugas secara berkala.",
                "Gunakan layanan dukungan mahasiswa atau kelompok belajar yang tersedia di kampus.",
            ],
        },
        "rendah": {
            "judul": "Risiko Rendah",
            "badge": "success",
            "ringkasan": (
                "Keseimbangan jam tidur, aktivitas fisik, dan dukungan sosial Anda saat ini tergolong baik "
                "dalam menopang aktivitas perkuliahan."
            ),
            "tindak_lanjut": [
                "Pertahankan kebiasaan tidur teratur, olahraga rutin, dan relasi sosial yang positif.",
                "Tetap lakukan evaluasi mandiri secara berkala terutama menjelang periode ujian.",
                "Layanan konseling kampus tetap terbuka kapan pun Anda membutuhkan ruang diskusi.",
            ],
        },
    }
    return panduan[kategori]



 # 4. ROUTES HALAMAN WEB & ENDPOINT

@app.route("/")
def index():
    return render_template("index.html", model_info=MODEL_BUNDLE)


@app.route("/form", methods=["GET"])
@app.route("/screening", methods=["GET"])
def form_kuesioner():
    return render_template("form.html", errors=[], form_data={}, model_info=MODEL_BUNDLE)


@app.route("/prediksi", methods=["POST"])
@app.route("/screening", methods=["POST"])
def proses_prediksi():
    is_api = request.is_json or request.headers.get("Accept") == "application/json"
    raw_data = request.get_json(silent=True) if request.is_json else request.form.to_dict()

    kode_anonim, fitur_bersih, errors = validasi_dan_parsing(raw_data or {})
    if errors:
        if is_api:
            return jsonify({"status": "error", "errors": errors}), 400
        return (
            render_template(
                "form.html",
                errors=errors,
                form_data=raw_data or {},
                model_info=MODEL_BUNDLE,
            ),
            400,
        )

    try:
        kategori, probs = jalankan_prediksi(fitur_bersih)
        simpan_riwayat(kode_anonim, kategori, probs)
    except Exception as exc:
        pesan_err = f"Terjadi kendala pemrosesan model: {exc}"
        if is_api:
            return jsonify({"status": "error", "errors": [pesan_err]}), 500
        return (
            render_template(
                "form.html",
                errors=[pesan_err],
                form_data=raw_data or {},
                model_info=MODEL_BUNDLE,
            ),
            500,
        )

    rekomendasi = siapkan_rekomendasi(kategori)

    if is_api:
        return jsonify(
            {
                "status": "ok",
                "kode_anonim": kode_anonim,
                "kategori_risiko": kategori,
                "probabilitas": {k: round(v, 4) for k, v in probs.items()},
                "tindak_lanjut": rekomendasi["tindak_lanjut"],
                "peringatan": "Hasil ini merupakan klasifikasi berbasis model untuk prioritas dukungan, bukan diagnosis medis.",
            }
        )

    return render_template(
        "hasil.html",
        kode_anonim=kode_anonim,
        kategori=kategori,
        probs=probs,
        rekomendasi=rekomendasi,
        model_info=MODEL_BUNDLE,
    )


@app.route("/riwayat")
def riwayat_prediksi():
    with get_db_connection() as conn:
        rows = conn.execute(
            """
            SELECT id, waktu_prediksi, kode_anonim, hasil_prediksi, prob_rendah, prob_sedang, prob_tinggi
            FROM riwayat_prediksi
            ORDER BY id DESC
            LIMIT 100
            """
        ).fetchall()
    return render_template("riwayat.html", riwayat=rows, model_info=MODEL_BUNDLE)


@app.route("/prioritas")
def halaman_prioritas():
    with get_db_connection() as conn:
        rows = conn.execute(
            """
            SELECT id, waktu_prediksi, kode_anonim, hasil_prediksi, prob_tinggi, prob_sedang, prob_rendah
            FROM riwayat_prediksi
            WHERE hasil_prediksi = 'tinggi' OR prob_tinggi >= ?
            ORDER BY prob_tinggi DESC, waktu_prediksi ASC
            """,
            (MODEL_BUNDLE["threshold_tinggi"],),
        ).fetchall()
    return render_template("prioritas.html", daftar_prioritas=rows, model_info=MODEL_BUNDLE)


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
