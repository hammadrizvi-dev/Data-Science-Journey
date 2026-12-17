"""Unit and notebook integrity tests for Data-Science-Journey."""

from __future__ import annotations

from pathlib import Path
import nbformat
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_notebooks_executed_and_clean() -> None:
    notebooks = [nb for nb in sorted(ROOT.rglob("*.ipynb")) if ".ipynb_checkpoints" not in nb.parts]
    assert len(notebooks) == 4
    for nb_path in notebooks:
        nb = nbformat.read(nb_path, as_version=4)
        for idx, cell in enumerate(nb.cells):
            src = cell.get("source", "")
            assert "/content/" not in src
            assert "C:\\" not in src and "D:\\" not in src
            if cell.cell_type == "code":
                assert cell.get("execution_count") is not None, f"{nb_path.name} cell[{idx}] is unexecuted"
                for out in cell.get("outputs", []):
                    assert out.get("output_type") != "error", f"{nb_path.name} cell[{idx}] error"


def test_case_study_metrics_match_datasets() -> None:
    orders = pd.read_csv(ROOT / "data" / "superstore_sales.csv")
    assert len(orders) == 9994
    assert round(float(orders["Profit"].sum() / orders["Sales"].sum() * 100), 2) == 12.47

    telco = pd.read_csv(ROOT / "data" / "telco_customer_churn.csv")
    assert len(telco) == 7043
    assert pd.to_numeric(telco["TotalCharges"], errors="coerce").isna().sum() == 11

    titanic = pd.read_csv(ROOT / "data" / "titanic_train.csv")
    assert len(titanic) == 891
    assert round(float(titanic["Survived"].mean() * 100), 2) == 38.38

    students = pd.read_csv(ROOT / "data" / "student_performance.csv")
    assert len(students) == 100
    assert abs(float(students["final_marks"].mean()) - 64.3) < 0.2
