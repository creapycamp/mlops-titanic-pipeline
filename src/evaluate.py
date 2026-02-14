import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

y_test = pd.read_csv("features/y_test.csv")
predictions = pd.read_csv("results/predictions.csv")

acc = accuracy_score(y_test, predictions)
prec = precision_score(y_test, predictions)
rec = recall_score(y_test, predictions)
f1 = f1_score(y_test, predictions)

with open("results/metrics.txt", "w") as f:
    f.write(f"Accuracy: {acc}\n")
    f.write(f"Precision: {prec}\n")
    f.write(f"Recall: {rec}\n")
    f.write(f"F1 Score: {f1}\n")

print("✅ Evaluation complete!")
