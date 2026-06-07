# 🤖 Intelligent User Feedback Analysis & Action System

An Agentic AI-powered multi-agent system designed to automate the analysis, classification, prioritization, and ticket generation workflow for SaaS and mobile application feedback.

The platform processes app store reviews and customer support emails, extracts actionable insights, identifies bugs and feature requests, assigns priorities, and generates structured engineering tickets automatically. Built using CrewAI/AutoGen and Streamlit, the system improves operational efficiency, reduces manual triaging effort, and ensures consistency across support and engineering workflows.

---

# 🚀 Features

* Multi-Agent AI Architecture
* Automated CSV Feedback Processing
* NLP-Based Feedback Classification
* Bug Severity & Technical Detail Extraction
* Feature Request Analysis
* Intelligent Priority Assignment
* Structured Ticket Generation
* Quality Validation & Consistency Checks
* Streamlit Monitoring Dashboard
* Processing Logs & Metrics Tracking
* Configurable Rules & Thresholds
* Robust Error Handling

---

# 🧠 How It Works

1. User feedback is collected from CSV files
2. CSV Reader Agent ingests reviews and support emails
3. Feedback Classifier Agent categorizes feedback into:

   * Bug
   * Feature Request
   * Praise
   * Complaint
   * Spam
4. Bug Analysis Agent extracts severity and technical details
5. Feature Extractor Agent analyzes feature requests
6. Ticket Creator Agent generates structured tickets
7. Quality Critic Agent validates ticket consistency and completeness
8. Final tickets, logs, and metrics are stored for monitoring and analysis

---

# 🛠️ Tech Stack

## Frontend

* Streamlit

## Agent Framework

* CrewAI / AutoGen

## Backend & Processing

* Python 3.11
* Pandas

## AI & NLP

* OpenAI / LLM APIs

## Data Storage

* CSV-Based Processing Pipeline

---

# 📂 Project Structure

```bash id="q2m8vn"
agentic-feedback-system/
│
├── agents/
│   ├── bug_analysis_agent.py
│   ├── classifier_agent.py
│   ├── csv_reader_agent.py
│   ├── feature_extractor_agent.py
│   ├── quality_critic_agent.py
│   └── ticket_creator_agent.py
│
├── data/
│   ├── app_store_reviews.csv
│   ├── support_emails.csv
│   └── expected_classifications.csv
│
├── output/
│   ├── generated_tickets.csv
│   ├── processing_log.csv
│   └── metrics.csv
│
├── utils/
│   ├── classifier.py
│   ├── logger.py
│   └── metrics.py
│
├── app.py
├── main.py
├── requirements.txt
└── .gitignore
```

---

# ⚙️ Installation

## Clone the Repository

```bash id="s9x4tr"
git clone https://github.com/pathak-builds/agentic-feedback-system.git
cd agentic-feedback-system
```

## Create Virtual Environment

```bash id="b5u1mc"
py -3.11 -m venv venv
```

Activate the environment:

### Windows

```bash id="g2r8wa"
venv\Scripts\activate
```

### Linux / Mac

```bash id="n6k3py"
source venv/bin/activate
```

## Install Dependencies

```bash id="v7q2zs"
pip install -r requirements.txt
```

---

# ▶️ Run the Application

## Execute Main Processing Pipeline

```bash id="m3f9xe"
python main.py
```

## Launch Streamlit Dashboard

```bash id="w8d4lt"
streamlit run app.py
```

---

# 📥 Input Files

The system processes:

* `app_store_reviews.csv`
* `support_emails.csv`
* `expected_classifications.csv`

---

# 📤 Output Files

Generated outputs include:

* `generated_tickets.csv`
* `processing_log.csv`
* `metrics.csv`

---

# 📸 Example Use Cases

* Detect app crashes and login failures
* Identify high-priority bugs automatically
* Extract feature requests from customer feedback
* Prioritize engineering tickets intelligently
* Monitor feedback analytics through dashboard
* Reduce manual customer support triaging

---

# 🚀 Future Improvements

* Jira / Trello / Slack Integration
* Real-Time Feedback Streaming APIs
* Advanced Sentiment & Emotion Analysis
* Vector Database Memory Integration
* RAG-Based Contextual Ticket Enrichment
* Multi-Language Feedback Support
* Human-in-the-Loop Approval Workflow
* Automated Root Cause Analysis
* Cloud Deployment with CI/CD
* AI-Powered Trend Forecasting Dashboard

---

# 👨‍💻 Author

Nimish Pathak
