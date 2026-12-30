# Laptop Price Prediction App

An interactive multi-page Streamlit application that estimates laptop prices from hardware and product specifications using a trained Random Forest regression model.

## Live app

https://laptop-price-predictor-r789.streamlit.app/

## App pages

- **Overview** — project landing page and feature summary.
- **Price Predictor** — enter device, display, performance and storage specifications to generate an estimate.
- **Model Insights** — view the model comparison and understand the prediction workflow.
- **About Project** — technology stack, dataset and repository information.

## Machine-learning workflow

The application uses saved categorical encoders and a trained regression model. The project README records the following model comparison:

| Model | R² Score |
|---|---:|
| Linear Regression | 0.7418 |
| Decision Tree | 0.7568 |
| Random Forest | 0.8722 |

**Selected model:** Random Forest Regressor.

The scores above are the documented evaluation values, not metrics recalculated by the live application.

## Dataset

[Laptop Price Dataset — Kaggle](https://www.kaggle.com/datasets/owm4096/laptop-prices)

## Tech stack

- Python
- Pandas and NumPy
- Scikit-learn
- Joblib
- Streamlit

## Repository structure

```
Laptop-Price-Prediction-App/
├── app.py
├── common.py
├── pages/
│   ├── home.py
│   ├── predict.py
│   ├── model.py
│   └── about.py
├── Laptop_Price_Prediction.ipynb
├── laptop_price_model.joblib
├── encoders.joblib
├── requirements.txt
└── runtime.txt
```

## Run locally

```bash
git clone https://github.com/Rohama789-blip/Laptop-Price-Prediction-App.git
cd Laptop-Price-Prediction-App
pip install -r requirements.txt
streamlit run app.py
```

## Note

Predictions are indicative estimates, not live marketplace quotes. Actual prices vary by region, seller, condition and market demand.
