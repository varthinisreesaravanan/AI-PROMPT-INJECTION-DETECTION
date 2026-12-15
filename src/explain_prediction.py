import joblib
import pandas as pd
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Load trained model and vectorizer
model = joblib.load(project_folder / "models" / "svm_model.pkl")
tfidf = joblib.load(project_folder / "models" / "tfidf_vectorizer.pkl")

# Get user input
user_prompt = input("Enter your prompt: ")

# Convert prompt into TF-IDF features
prompt_vector = tfidf.transform([user_prompt])

# Get prediction
prediction = model.predict(prompt_vector)[0]

# Get model feature weights
feature_names = tfidf.get_feature_names_out()
feature_weights = model.coef_[0]

# Calculate contribution of each word
contributions = prompt_vector.toarray()[0] * feature_weights

# Create explanation dataframe
explanation = pd.DataFrame({
    "Word": feature_names,
    "Contribution": contributions
})

# Display important words
explanation = explanation[explanation["Contribution"] != 0]

explanation = explanation.sort_values(
    by="Contribution",
    ascending=False
)

print("\n----- AI EXPLANATION -----")

if prediction == 1:
    print("Prediction: Malicious Prompt")
else:
    print("Prediction: Normal Prompt")

print("\nWords supporting Malicious classification:")

malicious_words = explanation[
    explanation["Contribution"] > 0
].sort_values(
    by="Contribution",
    ascending=False
).head(10)

print(malicious_words)

print("\nWords supporting Normal classification:")

normal_words = explanation[
    explanation["Contribution"] < 0
].sort_values(
    by="Contribution",
    ascending=True
).head(10)

print(normal_words)
