# Retail Sales Forecasting (Streamlit + XGBoost + Prophet)

A recruiter-ready project that forecasts retail weekly sales using an enriched dataset and provides an interactive dashboard.

## 📦 Project Structure

```
retail-sales-forecasting/
├─ app.py                      # Streamlit dashboard
├─ xgboost_model.ipynb         # XGBoost regression (MAPE)
├─ prophet_model.ipynb         # Prophet forecasting
├─ requirements.txt            # Dependencies
├─ data/
│  └─ retail_sales_50k.csv     # Enriched dataset (50k rows)
└─ README.md                   # Setup & usage
```

## 🚀 Setup (Local)

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## 🧠 Modeling

- **XGBoost**: Tree-based regression on enriched features; reports **MAPE**.
- **Prophet**: Univariate weekly series forecasting (optionally extend with regressors).

## 🌐 Deploy to Streamlit Cloud

1. Push this folder to GitHub (e.g., `retail-sales-forecasting`).
2. Go to https://share.streamlit.io or https://streamlit.io/cloud → **New app**.
3. Select your repo, branch, and set **Main file path** to `app.py`.
4. Click **Deploy** → You’ll get a public URL (share it on your resume!).

## 📊 Columns in `retail_sales_50k.csv`

- Date (datetime), Store, Department, Region, Category
- Weekly_Sales (float), Customers, Promotions (0/1), Holiday_Flag (0/1)
- Temperature (C), Fuel_Price, CPI, Unemployment, Online_Orders

## ✅ Tips for Resume

- Add validation metrics: `MAPE`, `RMSE`, feature importance.
- Include screenshots/GIF of dashboard in your README.
- Mention business impact: *promo lift*, *holiday spikes*, *top stores*.
