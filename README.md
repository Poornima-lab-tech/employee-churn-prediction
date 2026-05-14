# 🔍 ChurnSight — Employee Churn Prediction Dashboard

> An end-to-end analytics pipeline that predicts employee attrition using a **Random Forest classifier** and renders a fully interactive, dual-library dashboard (Plotly + Matplotlib).

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Dashboard Outputs](#dashboard-outputs)
- [Charts & Analytics](#charts--analytics)
- [Model Details](#model-details)
- [Key Findings](#key-findings)
- [Dependencies](#dependencies)
- [License](#license)

---

## Overview

ChurnSight turns raw HR data into actionable attrition intelligence. It synthesises (or accepts real) employee records, trains a Random Forest model, and exports a polished HTML dashboard that combines:

- **Plotly** — eight fully interactive, hover/zoom/pan charts
- **Matplotlib** — a nine-panel print-ready static report embedded in the same HTML file
- **KPI strip** — live model metrics (Accuracy, AUC, Precision, Recall, F1)
- **Risk callouts** — auto-generated narrative insights (highest-risk department, top churn driver, salary correlation)

---

## Features

| Category | Details |
|---|---|
| **ML Model** | Random Forest Classifier (sklearn), 200 estimators, depth 8 |
| **Evaluation** | ROC-AUC, Confusion Matrix, Precision, Recall, F1 |
| **Interactive charts** | 8 Plotly panels (bar, scatter, ROC, bubble) |
| **Static report** | 9 Matplotlib panels (PNG, 150 dpi, print-ready) |
| **Combined output** | Single self-contained HTML dashboard |
| **Design** | Dark *ChurnSight* theme, IBM Plex Mono + Playfair Display |

---

## Project Structure

```
churn-prediction/
│
├── churn_dashboard.py          # Main script — data, model, all charts
│
├── outputs/
│   ├── churn_analytics_dashboard.html   # ★ Combined interactive dashboard
│   ├── plotly_churn.html                # Standalone Plotly dashboard
│   └── matplotlib_churn_report.png     # Static Matplotlib report (150 dpi)
│
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

---

## Quick Start

### 1. Clone & set up environment

```bash
git clone https://github.com/your-org/churnsight.git
cd churnsight

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the dashboard generator

```bash
python churn_dashboard.py
```

### 4. Open the dashboard

```bash
# macOS
open outputs/churn_analytics_dashboard.html

# Linux
xdg-open outputs/churn_analytics_dashboard.html

# Windows
start outputs/churn_analytics_dashboard.html
```

---

## Dashboard Outputs

### `churn_analytics_dashboard.html` *(primary)*
Full self-contained dashboard — no server needed, open in any modern browser.

- **Header** — branding, dataset summary
- **KPI strip** — 6 live model metrics
- **Risk callouts** — 3 auto-generated narrative insights
- **Plotly section** — 8 interactive charts
- **Matplotlib section** — static 9-panel report image

### `plotly_churn.html`
Standalone interactive Plotly dashboard (CDN-hosted Plotly.js, no local assets needed).

### `matplotlib_churn_report.png`
High-resolution (150 dpi) static report suitable for presentations or PDF reports.

---

## Charts & Analytics

### Model Performance
| Chart | Library | Description |
|---|---|---|
| ROC Curve | Plotly + Matplotlib | FPR vs TPR with shaded AUC area |
| Confusion Matrix | Matplotlib | TP/TN/FP/FN with per-cell metrics |
| Feature Importance | Plotly + Matplotlib | Random Forest impurity importance scores |

### Churn Driver Analysis
| Chart | Library | Description |
|---|---|---|
| Churn by Department | Plotly + Matplotlib | Horizontal bar, colour-coded by risk level |
| Churn by Satisfaction | Plotly + Matplotlib | Grouped by Very Low / Low / Medium / High |
| Churn by Tenure | Plotly + Matplotlib | Bands: <1yr, 1–3yr, 3–6yr, 6–10yr, 10yr+ |
| Churn by Salary | Plotly + Matplotlib | Bands: <$50K → $100K+ |

### Employee Scatter Plots
| Chart | Library | Description |
|---|---|---|
| Salary vs Satisfaction | Plotly + Matplotlib | Churned (×) vs Retained (●) overlay |
| Monthly Hours vs Eval | Plotly + Matplotlib | Overwork + performance interaction |

---

## Model Details

```
Algorithm     : Random Forest Classifier
Estimators    : 200 trees
Max depth     : 8
Test split    : 25 %
Class balance : Threshold tuned to 0.30 (improves recall on minority class)
```

### Features used

| Feature | Description |
|---|---|
| `satisfaction` | Employee satisfaction score (0–1) |
| `last_eval` | Last performance evaluation score (0–1) |
| `projects` | Number of active projects |
| `monthly_hours` | Average monthly hours worked |
| `tenure_years` | Years at the company |
| `work_accidents` | Whether the employee had a work accident (0/1) |
| `promotions_3yr` | Number of promotions in the last 3 years |
| `salary_k` | Annual salary in $K |
| `age` | Employee age |

### Typical model results *(synthetic data, seed 99)*

| Metric | Value |
|---|---|
| Overall Churn Rate | ~21% |
| AUC | 0.741 |
| Accuracy | 75.3% |
| Precision | 49.3% |
| Recall | 49.3% |
| F1 Score | 49.3% |

> **Note:** Results will vary with real data. The synthetic dataset is designed to reflect realistic HR attrition patterns, not to maximise model scores.

---

## Key Findings *(from synthetic data)*

1. **Job Satisfaction** is the single strongest predictor of churn — employees scoring below 0.25 churn at nearly 3× the rate of highly satisfied peers.
2. **Overworked employees** (> 240 hrs/month) are significantly more likely to leave, regardless of salary.
3. **New hires (< 1 yr tenure)** have the highest early attrition risk — onboarding investment yields measurable retention gains.
4. **Salary below $50K** doubles churn probability; a targeted compensation review in the lowest band can reduce attrition by an estimated 8 percentage points.
5. **Promotions** are a strong retention lever — employees with even one promotion in 3 years churn at half the rate of stagnant peers.

---

## Dependencies

See [`requirements.txt`](requirements.txt) for pinned versions.

| Package | Version | Purpose |
|---|---|---|
| `numpy` | 2.4.4 | Numerical arrays |
| `pandas` | 3.0.2 | DataFrame manipulation |
| `scikit-learn` | 1.8.0 | Random Forest, metrics, train/test split |
| `matplotlib` | 3.10.8 | Static 9-panel report |
| `seaborn` | 0.13.2 | Extended matplotlib styling |
| `plotly` | 6.7.0 | Interactive HTML charts |
| `kaleido` | 1.3.0 | Plotly static image export (PNG/SVG/PDF) |

Requires **Python 3.9+**.

---

## License

MIT © 2024 ChurnSight Project. For demonstration and educational purposes.
Data generated synthetically — no real employee records are used or stored.
