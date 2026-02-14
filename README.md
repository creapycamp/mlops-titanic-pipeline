# 🚀 MLOps Titanic Survival Prediction Pipeline

An automated Machine Learning pipeline using **Makefile** on the Titanic dataset.

---

## 📌 Project Overview

This project demonstrates an end-to-end Machine Learning workflow automated using GNU Make.  
All stages including data download, preprocessing, feature engineering, model training, prediction, and evaluation are executed through a single command:

```bash
make all
```

---

## 🛠 Tech Stack

- Python
- GNU Make
- Pandas
- Scikit-learn
- Random Forest Classifier

---

## 📂 Project Structure

```
mlops-titanic-pipeline/
│
├── data/
├── features/
├── models/
├── results/
├── src/
├── Makefile
├── requirements.txt
└── README.md
```

---

## 🔄 Pipeline Stages

| Stage | Command | Description |
|-------|----------|------------|
| Setup | `make setup` | Install dependencies |
| Download | `make download-data` | Download dataset |
| Preprocess | `make preprocess` | Clean and prepare data |
| Features | `make features` | Feature engineering |
| Train | `make train` | Train Random Forest model |
| Predict | `make predict` | Generate predictions |
| Evaluate | `make evaluate` | Compute evaluation metrics |
| Full Pipeline | `make all` | Run complete workflow |

---

## 🤖 Model Used

- Random Forest Classifier
- Evaluation Metrics:
  - Accuracy
  - Precision
  - Recall
  - F1 Score

---

## ▶ How to Run

Clone the repository:

```bash
git clone https://github.com/creapycamp/mlops-titanic-pipeline.git
cd mlops-titanic-pipeline
make all
```

---

## 🎯 Key Learning Outcomes

- MLOps automation using Makefile
- Reproducible ML pipelines
- Model serialization
- Workflow orchestration
- Windows compatibility handling

---

## 👨‍💻 Author

Roman Hussain
