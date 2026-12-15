import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned training dataset
data = pd.read_csv(project_folder / "data" / "train_cleaned.csv")

# Separate input and output
X_text = data["text"]
y = data["label"]

# Convert text into numerical features
tfidf = TfidfVectorizer(max_features=5000)
X = tfidf.fit_transform(X_text)

print("Training data prepared successfully!")
print("Input shape:", X.shape)
print("Output shape:", y.shape)

# Create SVM model
model = LinearSVC()

# Train the model
model.fit(X, y)

print("\nSVM model training completed successfully!")

import joblib

# Create models folder if it doesn't exist
models_folder = project_folder / "models"
models_folder.mkdir(exist_ok=True)

# Save trained model and TF-IDF vectorizer
joblib.dump(model, models_folder / "svm_model.pkl")
joblib.dump(tfidf, models_folder / "tfidf_vectorizer.pkl")

print("\nModel and vectorizer saved successfully!")

from sklearn.metrics import accuracy_score

# Load test dataset
test_data = pd.read_csv(
    project_folder / "data" / "test_cleaned.csv"
)

# Convert test text using trained TF-IDF
X_test = tfidf.transform(test_data["text"])
y_test = test_data["label"]

# Predict test labels
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Evaluation Results")
print("Accuracy:", accuracy * 100, "%")

from sklearn.metrics import classification_report, confusion_matrix

# Detailed evaluation
print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["Normal", "Malicious"]
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

from sklearn.metrics import classification_report, confusion_matrix

# Detailed evaluation
print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["Normal", "Malicious"]
))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

