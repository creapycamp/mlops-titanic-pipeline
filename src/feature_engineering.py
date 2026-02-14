import pandas as pd
import os

df = pd.read_csv("data/processed/processed.csv")

# Create Family Size Feature
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

# Select useful features
features = df[["Pclass", "Sex", "Age", "Fare", "FamilySize", "Survived"]]

os.makedirs("features", exist_ok=True)
features.to_csv("features/features.csv", index=False)

print("✅ Feature engineering complete!")
