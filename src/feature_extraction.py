import pandas as pd
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned training dataset
file_path = project_folder / "data" / "train_cleaned.csv"

data = pd.read_csv(file_path)

print("Cleaned training dataset loaded successfully!")

print("\nDataset shape:")
print(data.shape)

print("\nFirst 5 prompts:")
print(data["text"].head())

from sklearn.feature_extraction.text import TfidfVectorizer

# Create TF-IDF vectorizer
tfidf = TfidfVectorizer(max_features=5000)

# Convert text into numerical features
X = tfidf.fit_transform(data["text"])

print("\nTF-IDF conversion completed!")

print("Feature matrix shape:", X.shape)

# Separate target labels
y = data["label"]

print("\nLabels prepared successfully!")
print("Label shape:", y.shape)

print("\nLabel distribution:")
print(y.value_counts())

# Load validation dataset
validation_data = pd.read_csv(
    project_folder / "data" / "validation_cleaned.csv"
)

X_validation = tfidf.transform(validation_data["text"])
y_validation = validation_data["label"]

# Load test dataset
test_data = pd.read_csv(
    project_folder / "data" / "test_cleaned.csv"
)

X_test = tfidf.transform(test_data["text"])
y_test = test_data["label"]

print("\nValidation and test features prepared!")

print("Validation shape:", X_validation.shape)
print("Test shape:", X_test.shape)