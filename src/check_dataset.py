import pandas as pd
from pathlib import Path

# Get the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Find the train dataset
file_path = project_folder / "data" / "train.csv"

print("Checking file:", file_path)

data = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print("\nFirst 5 rows:")
print(data.head())

print("\nDataset shape:")
print(data.shape)

print("\nColumn names:")
print(data.columns)

print("\nLabel counts:")
print(data["label"].value_counts())

print("\nSample prompts by label:")
print(data.groupby("label")["text"].first())

print("\nCategory and label relationship:")
print(pd.crosstab(data["category"], data["label"]))