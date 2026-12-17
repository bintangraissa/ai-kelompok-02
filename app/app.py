import math
import os
import re
import sqlite3
import uuid
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = Path(os.getenv("DB_PATH", BASE_DIR / "database" / "stres_kampus.db"))
MODEL_PATH = Path(os.getenv("MODEL_PATH", BASE_DIR / "models" / "model_stres.joblib"))
THRESHOLD_TINGGI = float(os.getenv("THRESHOLD_TINGGI", "0.40"))

# Urutan wajib sesuai ColumnTransformer pada .joblib:
# indeks 0-7 -> StandardScaler (numerik), indeks 8 -> OneHotEncoder (kategorikal)
FITUR_NUMERIK = [
    "semester",
    "beban_sks",
    "jam_tidur",
    "jam_kerja",
    "jam_layar",
    "olahraga_per_minggu",
    "dukungan_sosial",
    "ipk",
]
FITUR_KATEGORIKAL = ["jenis_kelamin"]
FITUR_NUMERIK = [
    "semester",
    "beban_sks",
    "jam_tidur",
    "jam_kerja",
    "jam_layar",
    "olahraga_per_minggu",
    "dukungan_sosial",
    "ipk",
]
FITUR_MODEL = FITUR_KATEGORIKAL + FITUR_NUMERIK

# Aturan rentang validasi input sesuai kamus data & struktur model final
ATURAN_VALIDASI = {
    "semester": {"label": "Semester", "tipe": int, "min": 1, "max": 8},
    "beban_sks": {"label": "Beban SKS", "tipe": int, "min": 12, "max": 24},
    "jam_tidur": {"label": "Rata-rata Jam Tidur/Hari", "tipe": float, "min": 0.0, "max": 24.0},
    # Verifikasi ulang terhadap notebook training: nilai mean ~1.7 dan max ~8 mengindikasikan satuan jam/hari
    "jam_kerja": {"label": "Jam Kerja Paruh Waktu/Hari", "tipe": float, "min": 0.0, "max": 24.0},
    "jam_layar": {"label": "Jam di Depan Layar/Hari", "tipe": float, "min": 0.0, "max": 24.0},
    "olahraga_per_minggu": {"label": "Hari Olahraga/Minggu", "tipe": int, "min": 0, "max": 7},
    "dukungan_sosial": {"label": "Dukungan Sosial (1-5)", "tipe": int, "min": 1, "max": 5},
    "ipk": {"label": "IPK Terakhir", "tipe": float, "min": 0.0, "max": 4.0},
}

# Kategori valid sesuai OneHotEncoder.categories_ di file .joblib
KATEGORI_VALID = {
    "jenis_kelamin": {
        "label": "Jenis Kelamin",
        "opsi": {
            "laki-laki": "Laki-laki",
            "perempuan": "Perempuan",
        },
    }
}

KELAS_NORMAL = ("rendah", "sedang", "tinggi")

app = Flask(__name__)


# ==========================================
# 1. MANAJEMEN DATABASE SQLITE (TANPA IDENTITAS)
# ==========================================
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


# ==========================================
# 2. PEMUATAN MODEL FINAL (.JOBLIB)
# ==========================================
def _ekstrak_metadata_pipeline(pipeline):
    estimator = pipeline
    sklearn_version = None
    if hasattr(pipeline, "named_steps"):
        estimator = pipeline.named_steps.get("model", pipeline)
        preprocessor = pipeline.named_steps.get("preprocessor")
        if preprocessor is not None and hasattr(preprocessor, "named_transformers_"):
            scaler = preprocessor.named_transformers_.get("numeric")
            sklearn_version = getattr(scaler, "_sklearn_version", None)

    return {
        "estimator_name": type(estimator).__name__,
        "sklearn_version": sklearn_version or "tidak diketahui",
        "has_feature_names": hasattr(pipeline, "feature_names_in_"),
        "n_features_in": int(getattr(pipeline, "n_features_in_", len(FITUR_MODEL))),
        "classes": [str(c).strip().lower() for c in getattr(pipeline, "classes_", [])],
    }


def muat_model():
    """Memuat model final dari joblib (Pipeline langsung maupun format dict)."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"File model final tidak ditemukan di: {MODEL_PATH}. "
            "Salin salah satu file .joblib final ke lokasi tersebut atau atur env MODEL_PATH."
        )

    loaded = joblib.load(MODEL_PATH)
    if isinstance(loaded, dict):
        pipeline = loaded["pipeline"]
        features = list(loaded.get("features", FITUR_MODEL))
        threshold_tinggi = float(loaded.get("threshold_tinggi", THRESHOLD_TINGGI))
        is_temporary = bool(loaded.get("is_temporary", False))
        version = loaded.get("version", f"v1.0-final-{type(pipeline).__name__}")
    else:
        pipeline = loaded
        features = FITUR_MODEL
        threshold_tinggi = THRESHOLD_TINGGI
        is_temporary = False
        meta_tmp = _ekstrak_metadata_pipeline(pipeline)
        version = f"v1.0-final-{meta_tmp['estimator_name']}"

    meta = _ekstrak_metadata_pipeline(pipeline)
    if meta["n_features_in"] != len(features):
        raise ValueError(
            f"Ketidakcocokan jumlah fitur: model mengharapkan {meta['n_features_in']} fitur, "
            f"tetapi konfigurasi FITUR_MODEL berisi {len(features)} fitur."
        )

    return {
        "pipeline": pipeline,
        "features": features,
        "threshold_tinggi": threshold_tinggi,
        "is_temporary": is_temporary,
        "version": version,
        "model_path": str(MODEL_PATH),
        **meta,
    }


MODEL_BUNDLE = muat_model()
init_db()


# ==========================================
# 3. VALIDASI INPUT & LOGIKA PREDIKSI
# ==========================================
def validasi_dan_parsing(raw_data: dict):
    errors = []
    fitur_bersih = {}

    # Validasi persetujuan etika (UU PDP)
    persetujuan = str(raw_data.get("persetujuan", "")).strip().lower()
    if persetujuan not in {"on", "true", "1", "ya", "setuju"}:
        errors.append("Lembar persetujuan penggunaan data anonim wajib dicentang.")

    # Validasi atau pembuatan kode anonim (mencegah input NIM/nama)
    kode_anonim = str(raw_data.get("kode_anonim", "")).strip()
    if not kode_anonim:
        kode_anonim = f"R-{uuid.uuid4().hex[:6].upper()}"
    elif re.fullmatch(r"\d{7,15}", kode_anonim):
        errors.append("Jangan masukkan NIM. Gunakan kode acak/alias non-identitas (misal: R-1024).")

    # Validasi 8 fitur numerik (indeks 0-7)
    for nama_kolom, aturan in ATURAN_VALIDASI.items():
        nilai_str = str(raw_data.get(nama_kolom, "")).strip()
        if nilai_str == "":
            errors.append(f"Field '{aturan['label']}' ({nama_kolom}) wajib diisi.")
            continue

        try:
            nilai_float = float(nilai_str)
            if not math.isfinite(nilai_float):
                errors.append(f"Field '{aturan['label']}' harus berupa angka berhingga yang valid.")
                continue
            if aturan["tipe"] is int:
                if not nilai_float.is_integer():
                    errors.append(f"Field '{aturan['label']}' harus berupa bilangan bulat.")
                    continue
                nilai = int(nilai_float)
            else:
                nilai = nilai_float
        except ValueError:
            errors.append(f"Field '{aturan['label']}' harus berupa angka yang valid.")
            continue

        if nilai < aturan["min"] or nilai > aturan["max"]:
            errors.append(
                f"Nilai '{aturan['label']}' ({nilai}) di luar rentang wajar "
                f"({aturan['min']} - {aturan['max']})."
            )
            continue

        fitur_bersih[nama_kolom] = nilai

    # Validasi fitur kategorikal (indeks 8: jenis_kelamin)
    for nama_kolom, aturan in KATEGORI_VALID.items():
        nilai_str = str(raw_data.get(nama_kolom, "")).strip()
        if nilai_str == "":
            errors.append(f"Field '{aturan['label']}' ({nama_kolom}) wajib dipilih.")
            continue

        nilai_kanonik = aturan["opsi"].get(nilai_str.lower())
        if nilai_kanonik is None:
            opsi_teks = ", ".join(aturan["opsi"].values())
            errors.append(
                f"Nilai '{aturan['label']}' tidak valid. Pilihan yang tersedia: {opsi_teks}."
            )
            continue

        fitur_bersih[nama_kolom] = nilai_kanonik

    return kode_anonim, fitur_bersih, errors


def jalankan_prediksi(fitur_bersih: dict):
    pipeline = MODEL_BUNDLE["pipeline"]
    urutan_fitur = MODEL_BUNDLE["features"]
    ambang_tinggi = MODEL_BUNDLE["threshold_tinggi"]

    baris = [[fitur_bersih[col] for col in urutan_fitur]]
    if MODEL_BUNDLE["has_feature_names"]:
        data_input = pd.DataFrame(baris, columns=urutan_fitur)
    else:
        # ColumnTransformer pada joblib dilatih memakai indeks integer 0..7 dan 8
        data_input = pd.DataFrame(baris)

    kelas_model = [str(k).strip().lower() for k in pipeline.classes_]
    prob_array = pipeline.predict_proba(data_input)[0]

    probs = {kelas: float(prob) for kelas, prob in zip(kelas_model, prob_array)}
    for k in KELAS_NORMAL:
        probs.setdefault(k, 0.0)

    # Aturan keputusan prioritas: jika probabilitas tinggi >= ambang batas -> tinggi
    if probs["tinggi"] >= ambang_tinggi:
        kategori = "tinggi"
    else:
        kategori = str(pipeline.predict(data_input)[0]).strip().lower()

    if kategori not in KELAS_NORMAL:
        kategori = max(KELAS_NORMAL, key=lambda k: probs[k])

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


# ==========================================
# 4. ROUTES HALAMAN WEB & ENDPOINT
# ==========================================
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
                "model": MODEL_BUNDLE["estimator_name"],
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
    host = os.getenv("FLASK_HOST", "127.0.0.1")
    port = int(os.getenv("FLASK_PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "0") == "1"
    app.run(host=host, port=port, debug=debug)