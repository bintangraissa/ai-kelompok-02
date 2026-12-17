"""Evaluate tuned models on the untouched test set."""

from __future__ import annotations

import csv
import os
import sys
from pathlib import Path
from typing import Any

import joblib
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_DIR = PROJECT_ROOT / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(RESULTS_DIR / ".matplotlib"))
import matplotlib.pyplot as plt
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    ConfusionMatrixDisplay,
)

from train_model import FEATURES, NUMERIC_FEATURES, TARGET, REQUIRED_COLUMNS, load_dataset, prepare_xy


TEST_PATH = PROJECT_ROOT / "data" / "dataset" / "processed" / "test_data.csv"
MODELS_DIR = PROJECT_ROOT / "models"
ALGORITHMS = {"knn": "KNN", "decision_tree": "Decision Tree", "random_forest": "Random Forest"}
LABELS = ["Rendah", "Sedang", "Tinggi"]


def evaluate_model(name: str, x: list[dict[str, Any]], y: list[str]) -> tuple[dict[str, Any], str]:
    model = joblib.load(MODELS_DIR / f"model_{name}.joblib")
    predictions = model.predict(x)
    metrics = {
        "algorithm": ALGORITHMS[name],
        "accuracy": accuracy_score(y, predictions),
        "precision_macro": precision_score(y, predictions, labels=LABELS, average="macro", zero_division=0),
        "recall_macro": recall_score(y, predictions, labels=LABELS, average="macro", zero_division=0),
        "f1_macro": f1_score(y, predictions, labels=LABELS, average="macro", zero_division=0),
        "recall_tinggi": recall_score(y, predictions, labels=["Tinggi"], average="macro", zero_division=0),
    }
    report = classification_report(y, predictions, labels=LABELS, target_names=LABELS, zero_division=0)
    matrix = confusion_matrix(y, predictions, labels=LABELS)
    display = ConfusionMatrixDisplay(confusion_matrix=matrix, display_labels=LABELS)
    display.plot(cmap="Blues", values_format="d")
    plt.title(f"Confusion Matrix - {ALGORITHMS[name]}")
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / f"confusion_matrix_{name}.png", dpi=150)
    plt.close()
    return metrics, report


def main() -> None:
    rows, _ = load_dataset(TEST_PATH)
    x, y = prepare_xy(rows)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    metrics_rows: list[dict[str, Any]] = []
    reports: list[str] = []
    for name in ALGORITHMS:
        metrics, report = evaluate_model(name, x, y)
        metrics_rows.append(metrics)
        reports.append(f"{metrics['algorithm']}\n{report}\nRecall kelas Tinggi: {metrics['recall_tinggi']:.6f}\n")
        print(
            f"{metrics['algorithm']}: accuracy={metrics['accuracy']:.6f}, "
            f"precision_macro={metrics['precision_macro']:.6f}, "
            f"recall_macro={metrics['recall_macro']:.6f}, "
            f"f1_macro={metrics['f1_macro']:.6f}, "
            f"recall_tinggi={metrics['recall_tinggi']:.6f}"
        )
    with (RESULTS_DIR / "perbandingan_model.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(metrics_rows[0]))
        writer.writeheader()
        writer.writerows(metrics_rows)
    with (RESULTS_DIR / "classification_report.txt").open("w", encoding="utf-8") as handle:
        handle.write("Evaluasi pada test_data.csv\n\n" + "\n".join(reports))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise
