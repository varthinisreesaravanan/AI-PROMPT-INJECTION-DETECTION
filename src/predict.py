import joblib
from pathlib import Path

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Load saved model
model = joblib.load(project_folder / "models" / "svm_model.pkl")

# Load saved TF-IDF vectorizer
tfidf = joblib.load(project_folder / "models" / "tfidf_vectorizer.pkl")

print("Model and vectorizer loaded successfully!")

# Get user input
user_prompt = input("\nEnter your prompt: ")

# Convert text into TF-IDF features
prompt_vector = tfidf.transform([user_prompt])

# Predict the prompt
prediction = model.predict(prompt_vector)

# Get risk score from SVM decision function
decision_score = model.decision_function(prompt_vector)[0]

# Convert score into a risk percentage (heuristic)
risk_score = 100 / (1 + pow(2.71828, -decision_score))


print("\n----- Prompt Detection Result -----")

if risk_score < 30:

    print("Result: Normal Prompt")
    print("Risk Score:", round(risk_score, 2), "%")
    print("Action: ALLOW")

elif risk_score < 70:
    print("Result: Suspicious Prompt")
    print("Risk Score:", round(risk_score, 2), "%")
    print("Action: REVIEW")

else:
    print("Result: Malicious Prompt")
    print("Risk Score:", round(risk_score, 2), "%")
    print("Action: BLOCK")