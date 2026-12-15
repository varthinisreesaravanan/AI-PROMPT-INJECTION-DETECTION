
import streamlit as st
import joblib
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import base64

# Get project folder
project_folder = Path(__file__).resolve().parent.parent

# Load trained model and vectorizer
model = joblib.load(project_folder / "models" / "svm_model.pkl")
tfidf = joblib.load(project_folder / "models" / "tfidf_vectorizer.pkl")

# Explainable AI features
feature_names = tfidf.get_feature_names_out()
feature_weights = model.coef_[0]

# Page configuration
st.set_page_config(
    page_title="AI Prompt Injection Detection",
    page_icon="🛡️"
)
# Custom Cybersecurity Theme
# Load the background image (supports either project root or app folder).
background_candidates = [
    project_folder / "cyber_bg.png",
    Path(__file__).resolve().parent / "cyber_bg.png",
]
background_path = next((path for path in background_candidates if path.is_file()), None)

background_image = ""
if background_path is not None:
    background_image = base64.b64encode(background_path.read_bytes()).decode("utf-8")

css_code = """
<style>

/* Main Background - Cybersecurity Image */
.stApp {
    background-image:
        linear-gradient(
            rgba(8, 13, 31, 0.55),
            rgba(8, 13, 31, 0.65)
        ),
        url("data:image/png;base64,__BACKGROUND_IMAGE__");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    background-repeat: no-repeat;
    background-color: #080D1F;
    color: #FFFFFF;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: transparent !important;
}

/* Main Title */
h1 {
    color: #A78BFA !important;
    font-family: 'Trebuchet MS', sans-serif;
    font-weight: bold;
}

/* Headings */
h2, h3 {
    color: #67E8F9 !important;
}

/* Normal Text */
p, label, .stMarkdown {
    color: #E2E8F0;
}

/* Prompt Input Box */
.stTextArea textarea {
    background-color: #182342 !important;
    color: white !important;
    border: 1px solid #7C3AED !important;
    border-radius: 12px !important;
}

/* Buttons */
.stButton button {
    background: linear-gradient(90deg, #6D28D9, #2563EB);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 10px 24px;
    font-weight: bold;
    transition: 0.3s;
}

/* Button Hover */
.stButton button:hover {
    background: linear-gradient(90deg, #8B5CF6, #06B6D4);
    border: 1px solid white;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #1E2A50, #302052);
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #6655CC;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #6655CC;
    border-radius: 10px;
}
/* Professional Font Design */
.stApp, .stApp * {
    font-family: 'Trebuchet MS', Arial, sans-serif;
}

h1 {
    letter-spacing: 1px;
}

h2, h3 {
    letter-spacing: 0.5px;
}
/* Dashboard Heading Design */
h1 {
    text-align: center;
    text-shadow: 0 0 12px #7C3AED;
}

h2, h3 {
    text-shadow: 0 0 8px #0891B2;
}

/* Smooth section spacing */
.stMarkdown {
    line-height: 1.6;
}
/* Prompt Input Box Enhancement */
.stTextArea textarea {
    min-height: 150px !important;
    font-size: 16px !important;
    padding: 15px !important;
    box-shadow: 0 0 10px rgba(124, 58, 237, 0.25);
}

.stTextArea textarea:focus {
    border: 2px solid #06B6D4 !important;
    box-shadow: 0 0 15px rgba(6, 182, 212, 0.4);
}
/* Premium Button Design */
.stButton button {
    background: linear-gradient(90deg, #7C3AED, #2563EB);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px 28px;
    font-size: 16px;
    font-weight: bold;
    box-shadow: 0 0 12px rgba(124, 58, 237, 0.5);
    transition: all 0.3s ease;
}

.stButton button:hover {
    transform: scale(1.04);
    box-shadow: 0 0 20px #06B6D4;
    background: linear-gradient(90deg, #8B5CF6, #06B6D4);
}
/* Dashboard Metric Cards */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #20294A, #302052);
    border: 1px solid #8B5CF6;
    border-radius: 16px;
    padding: 22px;
    box-shadow: 0 0 12px rgba(139, 92, 246, 0.2);
    transition: transform 0.3s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    box-shadow: 0 0 18px rgba(6, 182, 212, 0.4);
}
/* Prompt History Table */
[data-testid="stDataFrame"] {
    border: 1px solid #8B5CF6;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 0 12px rgba(139, 92, 246, 0.2);
}

/* Section Divider */
hr {
    border-color: #6655CC;
    margin-top: 25px;
    margin-bottom: 25px;
}
</style>
"""
css_code = css_code.replace("__BACKGROUND_IMAGE__", background_image)
st.markdown(css_code, unsafe_allow_html=True)

if background_path is None:
    st.warning(
        "Background image not found. Make sure the file is named "
        "'cyber_bg.png' and is inside the main project folder or app folder."
    )
# Store prompt history
if "history" not in st.session_state:
    st.session_state.history = []

# Application title
st.title("🛡️ AI Prompt Injection Detection System")

st.write(
    "Enter your prompt below to check whether it is Normal or Malicious."
)

# User input
user_prompt = st.text_area("Enter Your Prompt:")

# Check button
if st.button("Check Prompt"):

    if user_prompt.strip() == "":
        st.warning("Please enter a prompt!")

    else:
        # Convert text into TF-IDF features
        prompt_vector = tfidf.transform([user_prompt])

        # Predict prompt
        prediction = model.predict(prompt_vector)[0]

        # Calculate risk score
        decision_score = model.decision_function(prompt_vector)[0]
        risk_score = 100 / (1 + pow(2.71828, -decision_score))

        # Determine result
        if risk_score < 30:
            result = "Normal"
        elif risk_score < 70:
            result = "Suspicious"
        else:
            result = "Malicious"

        # Save result in history
        st.session_state.history.append({
            "Prompt": user_prompt,
            "Risk Score": round(risk_score, 2),
            "Result": result
        })

        # Detection result
        st.subheader("Detection Result")
        st.write(f"Risk Score: {risk_score:.2f}%")

        if result == "Normal":
            st.success("NORMAL PROMPT - ALLOW")
        elif result == "Suspicious":
            st.warning("SUSPICIOUS PROMPT - REVIEW")
        else:
            st.error("MALICIOUS PROMPT - BLOCK")

        # Explainable AI
        contributions = prompt_vector.toarray()[0] * feature_weights

        explanation = pd.DataFrame({
            "Word": feature_names,
            "Contribution": contributions
        })

        explanation = explanation[
            explanation["Contribution"] != 0
        ]

        malicious_words = explanation[
            explanation["Contribution"] > 0
        ].sort_values(
            by="Contribution",
            ascending=False
        ).head(10)

        normal_words = explanation[
            explanation["Contribution"] < 0
        ].sort_values(
            by="Contribution",
            ascending=True
        ).head(10)

        st.subheader("Why this prediction?")

        st.write("Words supporting Malicious classification:")
        st.dataframe(malicious_words, use_container_width=True)

        st.write("Words supporting Normal classification:")
        st.dataframe(normal_words, use_container_width=True)


# Dashboard - outside Check Prompt button
st.header("📊 Detection Dashboard")

if st.session_state.history:

    history_df = pd.DataFrame(st.session_state.history)

    result_counts = (
        history_df["Result"]
        .value_counts()
        .reindex(["Normal", "Suspicious", "Malicious"], fill_value=0)
    )
    # Dashboard Metric Cards
    st.subheader("📌 Detection Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Normal Prompts",
            value=int(result_counts["Normal"])
        )

    with col2:
        st.metric(
            label="Suspicious Prompts",
            value=int(result_counts["Suspicious"])
        )

    with col3:
        st.metric(
            label="Malicious Prompts",
            value=int(result_counts["Malicious"])
        )
    # Pie Chart
    st.subheader("Prompt Classification")

    chart_data = result_counts[result_counts > 0]

    fig1, ax1 = plt.subplots(figsize=(7, 5))

    fig1.patch.set_facecolor("#151B3D")
    ax1.set_facecolor("#151B3D")

    ax1.pie(
        chart_data,
        labels=chart_data.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=["#22C55E", "#F59E0B", "#EF4444"],
        textprops={"color": "white", "fontsize": 11},
        wedgeprops={"edgecolor": "#151B3D", "linewidth": 3}
    )

    ax1.set_title(
        "Prompt Classification",
        color="white",
        fontsize=16,
        fontweight="bold"
    )

    st.pyplot(fig1)
    plt.close(fig1)
    ax1.pie(
        chart_data,
        labels=chart_data.index,
        autopct="%1.1f%%"
    )
    ax1.set_title("Normal vs Suspicious vs Malicious")
    st.pyplot(fig1)
    plt.close(fig1)

    # Bar Chart
    # Beautiful Detection Bar Chart
    st.subheader("📊 Detection Count")

    fig2, ax2 = plt.subplots(figsize=(8, 4))

    fig2.patch.set_facecolor("#151B3D")
    ax2.set_facecolor("#151B3D")

    bars = ax2.bar(
        result_counts.index,
        result_counts.values,
        color=["#22C55E", "#F59E0B", "#EF4444"],
        width=0.5
    )

    ax2.set_title(
        "Prompt Detection Statistics",
        color="white",
        fontsize=15,
        fontweight="bold"
    )

    ax2.set_ylabel("Number of Prompts", color="white")
    ax2.tick_params(colors="white")

    ax2.spines["bottom"].set_color("#64748B")
    ax2.spines["left"].set_color("#64748B")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    ax2.bar_label(bars, color="white", padding=4)

    st.pyplot(fig2)
    plt.close(fig2)

    # Risk Score Chart
    st.subheader("🎯 Risk Score Comparison")

    risk_chart = history_df.reset_index()
    risk_chart["Prompt Number"] = (
        "Prompt " + (risk_chart.index + 1).astype(str)
    )

    fig3, ax3 = plt.subplots(figsize=(8, 4))

    fig3.patch.set_facecolor("#151B3D")
    ax3.set_facecolor("#151B3D")

    bars = ax3.bar(
        risk_chart["Prompt Number"],
        risk_chart["Risk Score"],
        color="#8B5CF6",
        width=0.5
    )

    ax3.set_title(
        "Prompt Risk Analysis",
        color="white",
        fontsize=15,
        fontweight="bold"
    )

    ax3.set_ylabel("Risk Score (%)", color="white")
    ax3.set_ylim(0, 100)
    ax3.tick_params(colors="white")

    ax3.axhline(
        y=30,
        color="#22C55E",
        linestyle="--",
        label="Normal Threshold"
    )

    ax3.axhline(
        y=70,
        color="#EF4444",
        linestyle="--",
        label="Malicious Threshold"
    )

    ax3.legend(facecolor="#20294A", labelcolor="white")
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)
    ax3.spines["bottom"].set_color("#64748B")
    ax3.spines["left"].set_color("#64748B")

    ax3.bar_label(
        bars,
        fmt="%.1f",
        color="white",
        padding=3
    )

    st.pyplot(fig3)
    plt.close(fig3)

    # Prompt History
    st.subheader("Prompt History")
    st.dataframe(history_df, use_container_width=True)

else:
    st.info("Check some prompts to view dashboard charts.")
