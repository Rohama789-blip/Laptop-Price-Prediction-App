#  Laptop Price Prediction App

##  Project Overview
This project predicts the price of a laptop based on its specifications using Machine Learning. The model is deployed as an interactive Streamlit web application where users can enter laptop specifications and get the predicted price instantly.

---

##  Problem Statement
Laptop prices depend on many factors such as company, processor, RAM, storage, GPU, operating system, and display specifications. This project aims to build a regression model that accurately predicts laptop prices from these features.

---

##  Dataset
**Dataset:** Laptop Price Dataset

https://www.kaggle.com/datasets/ionaskel/laptop-prices

---

##  Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

---

##  Machine Learning Models

The following regression models were trained and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

### Model Performance

| Model | R² Score |
|--------|----------|
| Linear Regression | 0.7418 |
| Decision Tree | 0.7568 |
| Random Forest | 0.8722 |

**Best Model:** Random Forest Regressor

---

##  Live Streamlit App

https://laptop-price-predictor-r789.streamlit.app/

---

##  Repository Structure

```
Laptop-Price-Prediction-App/
|__ Laptop_Price_Prediction.ipynb
│── app.py
│── laptop_price_model.joblib
│── encoders.joblib
│── requirements.txt
│── README.md
```

---

##  How to Run

1. Clone the repository

```bash
git clone https://github.com/Rohama789-blip/Laptop-Price-Prediction-App.git
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
streamlit run app.py
```

---

##  Features

- Predict laptop prices instantly
- User-friendly Streamlit interface
- Machine Learning-based prediction
- Fast and lightweight deployment

---

##  Author

**Rohama Kulsoom**

GitHub:
https://github.com/Rohama789-blip/Laptop-Price-Prediction-App
