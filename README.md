<div align="center">

# Data Science Journey

**Applied Exploratory Data Analysis, Feature Engineering, RFM Segmentation, and Interpretable ML Baselines across real-world datasets.**

![Python](https://img.shields.io/badge/Python_3.12-1C1917?style=flat-square&logo=python&logoColor=white)
![EDA & ML](https://img.shields.io/badge/Pandas_%C2%B7_Seaborn_%C2%B7_Scikit--Learn-115E59?style=flat-square)
![License: MIT](https://img.shields.io/badge/License-MIT-9F1239?style=flat-square)
[![Data Science & Python CI](https://github.com/hammadrizvi-dev/Data-Science-Journey/actions/workflows/ds-ci.yml/badge.svg)](https://github.com/hammadrizvi-dev/Data-Science-Journey/actions/workflows/ds-ci.yml)

</div>

---

![Applied Data Science, EDA & ML Case Studies](assets/ds_roadmap.svg)

## Case Studies (`01–04` — All Executed End-to-End)

| # | Case Study | Dataset & Scale | Verified Key Insights | Folder |
|---|---|---|---|---|
| **01** | **Superstore Retail Margin & RFM** | US Superstore (`9,994` lines / `5,009` orders) | `$2,297,200.86` sales, `$286,397.02` profit (`12.47%` margin); discounts `>20%` collapse margin (`-15.3%` at `21–40%`, `-77.4%` above `40%`); RFM segmentation & yearly cohort retention | [`01-superstore-retail-analytics`](01-superstore-retail-analytics/README.md) |
| **02** | **IBM Telco Customer Churn** | IBM Telco (`7,043` accounts) | `26.54%` churn; `Month-to-month` (`42.7%`) vs `Two year` (`2.8%`); cleans 11 `TotalCharges` blanks; 5-fold CV `LogisticRegression` hits `0.8455 ± 0.0108` ROC-AUC | [`02-telco-churn-analytics`](02-telco-churn-analytics/README.md) |
| **03** | **Titanic Survival EDA** | Titanic (`891` train + `418` test) | `38.38%` survival (`96.8%` Class 1 female vs `13.5%` Class 3 male); `Title`, `Deck`, per-ticket `IndividualFare`, group median `Age` imputation, `FamilyType` (`57.9%` small family) | [`03-titanic-survival-eda`](03-titanic-survival-eda/README.md) |
| **04** | **Student Performance Analysis** | Student Records (`100` rows) | Mean `final_marks = 64.3`; Pearson correlations `study_hours` (`r = 0.480`), `previous_marks` (`r = 0.462`), `attendance` (`r = 0.388`); `0` outliers under `1.5 × IQR` | [`04-student-performance-eda`](04-student-performance-eda/README.md) |

> **Looking for Core Python, Stdlib Data Engineering Utilities, NumPy/Pandas/Visualization Drills, Streamlit & 7 PDF Handbooks?**  
> All foundational Python & data library modules live cleanly in the companion repository **[`Python-Journey`](https://github.com/hammadrizvi-dev/Python-Journey)**.

## Visual Highlights

<p align="center">
  <img src="assets/eda_case_study_highlights.png" alt="Superstore discount margin cliff and Telco churn risk" width="840"><br><br>
  <img src="assets/titanic_and_student_summary.png" alt="Titanic survival and Student performance correlation charts" width="840">
</p>

## Quick Start & Verification

```bash
git clone https://github.com/hammadrizvi-dev/Data-Science-Journey.git
cd Data-Science-Journey
pip install -r requirements.txt
python scripts/verify_all.py
```

---

Maintained by [Hammad Rizvi](https://github.com/hammadrizvi-dev) · [Portfolio](https://hammadrizvi.tech/) · [Python-Journey](https://github.com/hammadrizvi-dev/Python-Journey) · [MIT License](LICENSE)
