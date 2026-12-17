# Credit Card Fraud Detector

import os
import pandas as pd

DATA_PATH = os.path.join("data", "creditcard.csv")

df = pd.read_csv(DATA_PATH)

fraud = int(df["Class"].sum())
legit = len(df) - fraud

print(f"Rows: {len(df)}")
print(f"Legitimate: {legit}")
print(f"Fraud: {fraud}")
print(f"Fraud rate: {round((fraud / len(df)) * 100, 3)}%")
