# Dokumentasi Model Terbaik

Dokumen ini dibuat setelah validasi ulang artefak `models/model_terbaik.joblib`.
Validasi dilakukan tanpa training ulang dan tanpa mengubah dataset.

## Model terbaik

Model terbaik adalah **Random Forest Classifier** hasil hyperparameter tuning dengan
5-fold `StratifiedKFold` dan scoring `f1_macro` pada `train_data.csv`.

Parameter terbaik yang terverifikasi dari model tersimpan:

```text
n_estimators: 200
max_depth: 10
min_samples_leaf: 2
max_features: sqrt
random_state: 42
```

F1 macro cross-validation terbaik yang tercatat di `results/cv_results.csv` adalah
`0.7177279005715079`.

## Pipeline dan preprocessing

`model_terbaik.joblib` dapat dimuat sebagai `sklearn.pipeline.Pipeline` dengan dua
tahap:

1. `preprocessor`: `ColumnTransformer`
   - kolom posisi 1 sampai 8: `StandardScaler`
   - kolom posisi 0: `OneHotEncoder(handle_unknown="ignore")`
2. `model`: `RandomForestClassifier`

Model disimpan bersama preprocessing-nya, sehingga input mentah tidak perlu
diencoding atau diskalakan secara manual.

## Fitur input

Input prediksi harus memiliki tepat sembilan kolom berikut, dalam urutan ini:

```text
jenis_kelamin
semester
beban_sks
jam_tidur
jam_kerja
jam_layar
olahraga_per_minggu
dukungan_sosial
ipk
```

`respondent_id`, `tingkat_risiko`, dan `target_encoded` bukan fitur prediksi dan
tidak boleh dikirim ke model.

Karena pipeline pada saat training menerima array tanpa metadata nama kolom,
nama kolom di atas adalah kontrak input aplikasi dan urutannya wajib dipertahankan.
Pengujian DataFrame dengan nama dan urutan tersebut berhasil.

## Memuat model

Jalankan dari root proyek:

```python
import joblib

model = joblib.load("models/model_terbaik.joblib")
```

## Format dan contoh prediksi satu mahasiswa

Gunakan `pandas.DataFrame` satu baris dengan sembilan kolom fitur dalam urutan yang
telah ditentukan:

```python
import joblib
import pandas as pd

model = joblib.load("models/model_terbaik.joblib")

data_mahasiswa = pd.DataFrame([{
    "jenis_kelamin": "Perempuan",
    "semester": 3,
    "beban_sks": 20,
    "jam_tidur": 6.5,
    "jam_kerja": 1.0,
    "jam_layar": 7.0,
    "olahraga_per_minggu": 2,
    "dukungan_sosial": 3,
    "ipk": 3.25,
}])

prediksi = model.predict(data_mahasiswa)
print(prediksi[0])
```

Output merupakan salah satu kelas:

```text
Rendah
Sedang
Tinggi
```

## Hasil validasi artefak

Pemeriksaan aktual yang berhasil:

- `model_terbaik.joblib` berhasil dimuat dengan Joblib.
- Tipe objek adalah `Pipeline`.
- Pipeline memiliki tahap `preprocessor` dan `model`.
- Tahap preprocessing bertipe `ColumnTransformer`.
- Tahap model bertipe `RandomForestClassifier`.
- Parameter model sama dengan `model_random_forest.joblib`.
- Prediksi pada seluruh test set sama antara kedua artefak tersimpan.
- Prediksi setelah memuat ulang model kembali konsisten.
- Prediksi lima baris test pertama: `Tinggi`, `Rendah`, `Sedang`, `Sedang`, `Sedang`.
- Prediksi satu baris DataFrame berhasil; contoh baris test pertama menghasilkan `Tinggi`.
