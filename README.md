# AI PROMPT INJECTION DETECTION
AI - Based Prompt Injection Detection and Prevention System Using Machine Learning and Streamlit.

🛡️ AI-Based Prompt Injection Detection and Prevention System

📌 Project Overview

The AI-Based Prompt Injection Detection and Prevention System is a Machine Learning-based application designed to identify potentially malicious prompt injection attacks.

The system analyzes user prompts and classifies them as Normal, Suspicious, or Malicious. It uses TF-IDF for feature extraction and a Support Vector Machine (SVM) model for classification.

A Streamlit web application provides an interactive interface to check prompts, view risk scores, and understand prediction results.

🎯 Objectives

- Detect potentially malicious prompt injection inputs.
- Classify prompts into Normal, Suspicious, and Malicious categories.
- Calculate a heuristic risk score for each prompt.
- Provide explainable predictions using word contributions.
- Display detection statistics through interactive charts.

🛠️ Technologies Used

- Python
- Machine Learning
- Scikit-learn
- TF-IDF Vectorization
- Support Vector Machine (SVM)
- Pandas
- Matplotlib
- Streamlit
- Joblib

⚙️ Project Workflow

1. Dataset Collection
2. Data Preprocessing
3. Feature Extraction using TF-IDF
4. Model Training using SVM
5. Model Evaluation
6. Prompt Prediction
7. Risk Score Calculation
8. Explainable AI
9. Streamlit Dashboard

📂 Project Structure

AI-PROMPT-INJECTION-DETECTION/
│
├── app/
│   └── app.py
│
├── data/
│   ├── train.csv
│   ├── validation.csv
│   └── test.csv
│
├── models/
│   ├── svm_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── src/
│   ├── preprocess_data.py
│   ├── feature_extraction.py
│   ├── train_model.py
│   ├── predict.py
│   └── explain_prediction.py
│
├── cyber_bg.png
├── main.py
├── requirements.txt
└── README.md

📊 Model Performance

The trained SVM model achieved approximately 95.33% accuracy on the test dataset.

Metric| Normal| Malicious
Precision| 0.97| 0.94
Recall| 0.92| 0.98
F1-Score| 0.94| 0.96

🚦 Risk Classification

The application uses the following heuristic risk-score thresholds:

Risk Score| Classification| Action
Below 30%| Normal| ALLOW
30%–69.99%| Suspicious| REVIEW
70% and above| Malicious| BLOCK

Note: The risk score is a heuristic score and not a calibrated probability.

✨ Key Features

- Prompt Injection Detection
- Normal, Suspicious and Malicious Classification
- Risk Score Analysis
- Explainable AI using word contributions
- Interactive Streamlit Dashboard
- Prompt Detection History
- Visual Charts and Statistics
- Cybersecurity-themed User Interface

🚀 Installation and Execution

1. Clone the Repository

git clone https://github.com/varthinreesaravanan/AI-PROMPT-INJECTION-DETECTION.git

2. Open the Project Folder

cd AI-PROMPT-INJECTION-DETECTION

3. Install Dependencies

pip install -r requirements.txt

4. Run the Streamlit Application

python -m streamlit run app/app.py

The application will open in your browser.

📚 Dataset

Dataset used: "Prompt Injection Dataset – Hugging Face" (https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset)

🔮 Future Enhancements

- Improve detection accuracy with larger and more diverse datasets.
- Explore advanced machine learning and deep learning models.
- Enhance security testing against different prompt injection techniques.
- Improve dashboard visualizations and reporting.

👩‍💻 Project Information

Project Title: AI-Based Prompt Injection Detection and Prevention System

Domain: Artificial Intelligence and Machine Learning

Application: Streamlit Web Application

---

This project is developed as an academic mini project to demonstrate machine learning-based prompt injection detection. It is a prototype and does not guarantee complete protection against all prompt injection attacks.
