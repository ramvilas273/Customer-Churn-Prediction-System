# 📊 Customer Churn Prediction System

Machine Learning project to predict whether a customer will leave a service or stay.

Includes a Streamlit web application for real-time churn prediction.

---

## 🚀 Features

- Predict Customer Churn
- Real-time Streamlit App
- Multiple Classification Models Comparison
- Hyperparameter Tuning using GridSearchCV

---

## 📁 Dataset

Dataset: `customer_churn_data.csv`

### Features
- Age
- Gender
- Tenure
- Monthly Charges

### Target
- Churn (Yes / No)

---

## 🤖 Models Used

| Model | Accuracy |
|-------|----------|
| Logistic Regression | 0.91 |
| KNeighborsClassifier | **0.92** |
| SVC | 0.91 |
| DecisionTreeClassifier | 0.87 |
| RandomForestClassifier | 0.91 |

✅ Best Model: KNeighborsClassifier

---

## ⚙️ Best Parameters

### KNN
```python
{
 'n_neighbors': 9,
 'weights': 'uniform'
}
```

### SVC
```python
{
 'C': 0.01,
 'kernel': 'linear'
}
```

### Decision Tree
```python
{
 'criterion': 'gini',
 'max_depth': 20,
 'min_samples_leaf': 4,
 'min_samples_split': 2,
 'splitter': 'random'
}
```

### Random Forest
```python
{
 'bootstrap': True,
 'max_features': 2,
 'n_estimators': 128
}
```

---

## 📊 Model Performance

- KNN Accuracy: **92%**
- Logistic Regression Accuracy: 91%
- SVC Accuracy: 91%
- Random Forest Accuracy: 91%
- Decision Tree Accuracy: 87%

---

## 💻 Streamlit App

Users can:
- Enter customer details
- Predict customer churn instantly

---

## ▶️ Run Project

### Install Requirements

```bash
pip install -r requirements.txt
```

### Run App

```bash
streamlit run app.py
```

---

## 📦 Files

- app.py
- customer.ipynb
- customer_churn_data.csv
- model.pkl
- scaler.pkl

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit

---

## 👨‍💻 Author

Ram Vilas
