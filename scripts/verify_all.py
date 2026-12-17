"""Verify all 4 Data-Science-Journey notebooks, datasets, and pytest assertions."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys
import time

import nbformat
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def verify_notebooks() -> int:
    notebooks = sorted(ROOT.rglob("*.ipynb"))
    notebooks = [nb for nb in notebooks if ".venv" not in nb.parts and ".ipynb_checkpoints" not in nb.parts]
    assert len(notebooks) == 4, f"Expected 4 executed notebooks, found {len(notebooks)}"

    for nb_path in notebooks:
        nb = nbformat.read(nb_path, as_version=4)
        for idx, cell in enumerate(nb.cells):
            src = cell.get("source", "")
            assert "/content/" not in src
            assert "C:\\" not in src and "D:\\" not in src
            if cell.cell_type == "code":
                assert cell.get("execution_count") is not None, f"{nb_path.name} cell[{idx}] is unexecuted"
                for out in cell.get("outputs", []):
                    assert out.get("output_type") != "error", f"{nb_path.name} cell[{idx}] raised error"
    print(f"[PASS] Notebooks ({len(notebooks)}/4 executed, zero errors, zero hardcoded paths)")
    return len(notebooks)


def verify_datasets() -> None:
    assert len(pd.read_csv(ROOT / "data" / "superstore_sales.csv")) == 9994
    assert len(pd.read_csv(ROOT / "data" / "telco_customer_churn.csv")) == 7043
    assert len(pd.read_csv(ROOT / "data" / "titanic_train.csv")) == 891
    assert len(pd.read_csv(ROOT / "data" / "titanic_test.csv")) == 418
    assert len(pd.read_csv(ROOT / "data" / "student_performance.csv")) == 100
    print("[PASS] Datasets (5/5 CSVs verified)")


def run_pytest() -> None:
    proc = subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"], cwd=ROOT, capture_output=True, text=True)
    print(proc.stdout.strip())
    if proc.returncode != 0:
        print(proc.stderr.strip())
        raise SystemExit(proc.returncode)


def main() -> int:
    t0 = time.perf_counter()
    verify_datasets()
    n_nbs = verify_notebooks()
    run_pytest()
    print(f"\nVerified 5 datasets, {n_nbs} executed notebooks, and pytest suite in {time.perf_counter() - t0:.2f}s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
