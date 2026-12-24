# Multi-Stage Customer Intelligence System

Predicts which telecom customers are likely to leave, sorts them into risk tiers and segments, and suggests a retention action for each.
*Academic project, 2025-26. Added to GitHub in December 2026.*
**Live demo:** https://soft-torrone-c67f61.netlify.app/

The demo runs entirely in the browser using [stlite](https://github.com/whitphx/stlite), so the first load takes a little while.

## Hosting

- **Web app:** hosted on Netlify. `index.html` loads `app.zip` with stlite. Run `python build_app_zip.py` after changing the app.
- **REST API:** built with FastAPI and deployed on AWS EC2 during the project. The AWS free plan has expired, so it is no longer running. See [deploy/ec2](deploy/ec2/README.md) for screenshots and setup.

![FastAPI Swagger UI](docs/screenshots/api-swagger.png)

## Run the API locally

```bash
pip install -r api/requirements.txt
uvicorn api.main:app --reload
```

Then open http://127.0.0.1:8000/docs.

## Features

| Page | What it does |
|---|---|
| Dashboard | Exploratory analysis of the dataset |
| Predict | Churn probability for one customer entered by hand |
| Batch Upload | Predictions for a CSV of customers |
| Analytics | Model comparison and feature importance |
| Segmentation | K-Means customer segments |
| Recommendations | Rule-based retention actions |

## How it works

1. Clean the data and convert `TotalCharges` to numbers
2. Encode categorical columns and scale numeric ones
3. Add three features: `charges_per_month`, `customer_value`, `service_count`
4. Compare five classifiers
5. Assign a risk tier: High (70% or more), Medium (40% to 70%), Low (under 40%)
6. Group customers into four segments with K-Means

## Results (20% test split)

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| **Logistic Regression** | 0.802 | 0.646 | 0.567 | 0.604 | **0.836** |
| Gradient Boosting | 0.792 | 0.638 | 0.508 | 0.565 | 0.834 |
| Random Forest | 0.778 | 0.603 | 0.484 | 0.537 | 0.816 |
| Decision Tree | 0.783 | 0.640 | 0.422 | 0.509 | 0.814 |
| XGBoost | 0.771 | 0.575 | 0.532 | 0.553 | 0.807 |

Logistic Regression is the saved model, chosen on ROC-AUC.

## Run locally

Needs Python 3.11 or newer.

```bash
git clone https://github.com/rajvithacker-ds/multi-stage-customer-intelligence-system.git
cd multi-stage-customer-intelligence-system
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app/app.py
```

To retrain the models and rebuild everything in `models/`:

```bash
python train_pipeline.py
```

## Project structure

```
api/             FastAPI REST API
deploy/ec2/      EC2 setup script, service file and notes
Dataset/         IBM Telco Customer Churn CSV
models/          Saved model, scaler, K-Means and results
src/             Preprocessing, features, training, prediction, segmentation
streamlit_app/   App entry point, six pages and styles
train_pipeline.py  Runs training end to end
docs/            Screenshots from the deployment
app.zip          Code, data and models for the browser version
index.html       Browser (stlite) version used by the live demo
_redirects       Netlify routing
```

## Dataset

IBM Telco Customer Churn sample data: 7,043 customers, 21 columns.

## Team

- Ninad Joshi: FastAPI REST API and AWS EC2 deployment
- Rajvi Thacker

## Tech stack

Python, pandas, NumPy, scikit-learn, XGBoost, Plotly, Streamlit, stlite, FastAPI, AWS EC2, Netlify
