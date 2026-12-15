import pandas as pd
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Load training dataset
file_path = project_folder / "data" / "train.csv"
data = pd.read_csv(file_path)

print("Dataset loaded successfully!")

# Check missing values
print("\nMissing values in each column:")
print(data.isnull().sum())

# Check duplicate records
print("\nDuplicate rows:")
print(data.duplicated().sum())

# Check empty text values
empty_text = data["text"].str.strip().eq("").sum()

print("\nEmpty text rows:", empty_text)

# Clean text by removing extra spaces
data["text"] = data["text"].str.strip()
data["text"] = data["text"].str.replace(r"\s+", " ", regex=True)

print("\nText cleaning completed!")
print(data["text"].head())

# Save cleaned dataset
output_path = project_folder / "data" / "train_cleaned.csv"

data.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Saved location:", output_path)

# Clean validation and test datasets

for split in ["validation", "test"]:

    input_path = project_folder / "data" / f"{split}.csv"

    split_data = pd.read_csv(input_path)

    # Clean text
    split_data["text"] = split_data["text"].str.strip()
    split_data["text"] = split_data["text"].str.replace(
        r"\s+", " ", regex=True
    )

    # Save cleaned dataset
    output_path = project_folder / "data" / f"{split}_cleaned.csv"

    split_data.to_csv(output_path, index=False)

    print(f"{split} dataset cleaned and saved successfully!")