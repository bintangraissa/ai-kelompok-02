"""Tune and train the three stress-risk classification models."""

from __future__ import annotations

import csv
import sys
from pathlib import Path
from typing import Any

import joblib
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TRAIN_PATH = PROJECT_ROOT / "data" / "dataset" / "processed" / "train_data.csv"
MODELS_DIR = PROJECT_ROOT / "models"
RESULTS_DIR = PROJECT_ROOT / "results"

CATEGORICAL_FEATURES = ["jenis_kelamin"]
NUMERIC_FEATURES = [
    "semester",
    "beban_sks",
    "jam_tidur",
    "jam_kerja",
    "jam_layar",
    "olahraga_per_minggu",
    "dukungan_sosial",
    "ipk",
]
FEATURES = CATEGORICAL_FEATURES + NUMERIC_FEATURES
FEATURE_ORDER = FEATURES
TARGET = "tingkat_risiko"
REQUIRED_COLUMNS = ["respondent_id", *FEATURES, TARGET, "target_encoded"]


def load_dataset(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    """Load CSV and validate the schema without modifying the source file."""
    if not path.is_file():
        raise FileNotFoundError(f"Dataset tidak ditemukan: {path}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = reader.fieldnames or []
        missing_columns = [column for column in REQUIRED_COLUMNS if column not in columns]
        if missing_columns:
            raise ValueError(f"Kolom wajib tidak ditemukan di {path.name}: {missing_columns}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"Dataset kosong: {path}")
    for row_number, row in enumerate(rows, start=2):
        for column in FEATURES + [TARGET]:
            if row.get(column, "").strip() == "":
                raise ValueError(f"Nilai kosong pada {path.name}, baris {row_number}, kolom {column}")
    return rows, columns


def prepare_xy(rows: list[dict[str, Any]]) -> tuple[list[list[Any]], list[str]]:
    """Keep only approved features and convert numeric columns to numbers."""
    x_rows: list[list[Any]] = []
    y: list[str] = []
    for row in rows:
        x_rows.append([row["jenis_kelamin"]] + [float(row[column]) for column in NUMERIC_FEATURES])
        y.append(row[TARGET])
    return x_rows, y


def build_preprocessor() -> ColumnTransformer:
    return ColumnTransformer(
        transformers=[
            ("numeric", StandardScaler(), list(range(1, len(FEATURE_ORDER)))),
            ("categorical", OneHotEncoder(handle_unknown="ignore"), [0]),
        ],
        remainder="drop",
    )


def build_experiments() -> dict[str, tuple[Any, dict[str, list[Any]]]]:
    return {
        "knn": (
            KNeighborsClassifier(),
            {
                "model__n_neighbors": [3, 5, 7, 9, 11],
                "model__weights": ["uniform", "distance"],
                "model__p": [1, 2],
            },
        ),
        "decision_tree": (
            DecisionTreeClassifier(random_state=42),
            {
                "model__criterion": ["gini", "entropy"],
                "model__max_depth": [None, 3, 5, 7, 10],
                "model__min_samples_leaf": [1, 2, 5],
            },
        ),
        "random_forest": (
            RandomForestClassifier(random_state=42, n_jobs=1),
            {
                "model__n_estimators": [100, 200],
                "model__max_depth": [None, 5, 10, 15],
                "model__min_samples_leaf": [1, 2, 5],
                "model__max_features": ["sqrt", "log2"],
            },
        ),
    }


def write_cv_results(records: list[dict[str, Any]]) -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    fields = sorted({key for record in records for key in record})
    with (RESULTS_DIR / "cv_results.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def main() -> None:
    rows, _ = load_dataset(TRAIN_PATH)
    x, y = prepare_xy(rows)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    cv_records: list[dict[str, Any]] = []
    fitted_models: dict[str, GridSearchCV] = {}

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    for name, (model, parameter_grid) in build_experiments().items():
        pipeline = Pipeline([("preprocessor", build_preprocessor()), ("model", model)])
        search = GridSearchCV(
            estimator=pipeline,
            param_grid=parameter_grid,
            scoring="f1_macro",
            cv=cv,
            n_jobs=1,
            refit=True,
            return_train_score=False,
        )
        print(f"Tuning {name}...")
        search.fit(x, y)
        fitted_models[name] = search
        joblib.dump(search.best_estimator_, MODELS_DIR / f"model_{name}.joblib")
        for index, params in enumerate(search.cv_results_["params"]):
            cv_records.append(
                {
                    "algorithm": name,
                    "rank_test_score": search.cv_results_["rank_test_score"][index],
                    "mean_test_f1_macro": search.cv_results_["mean_test_score"][index],
                    "std_test_f1_macro": search.cv_results_["std_test_score"][index],
                    "params": repr(params),
                }
            )
        print(f"  best_cv_f1_macro={search.best_score_:.6f}")
        print(f"  best_params={search.best_params_}")

    write_cv_results(cv_records)
    best_name = max(fitted_models, key=lambda key: fitted_models[key].best_score_)
    joblib.dump(fitted_models[best_name].best_estimator_, MODELS_DIR / "model_terbaik.joblib")
    print(f"Model terbaik CV: {best_name} (F1 macro={fitted_models[best_name].best_score_:.6f})")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise
