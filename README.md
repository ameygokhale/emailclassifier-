#  Multi-Task Email Classification System  
### Job Category • Urgency • Sentiment — End-to-End ML Pipeline

![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green.svg)

This project is an **AI-powered email intelligence system** that connects to your inbox via IMAP and automatically classifies incoming emails across **three different tasks**:

### Job Category Classification  
(interview, outreach, offer, rejection, spam, other)

### Urgency Prediction  
(urgent / not urgent)

### Sentiment Analysis  
(positive / neutral / negative)

It features a complete ML pipeline (training → inference → email ingestion), clean modular code, and a fully functional CLI—making it a great showcase of both software engineering and machine learning capabilities.

---

## Features

### 3 Independent ML Models
All trained with:

- **TF-IDF embeddings**
- **Logistic Regression**
- **Probability outputs**
- **Model persistence via joblib**

### Real-Email Inbox Integration

- Connects to IMAP (Gmail supported)
- Fetches real emails
- Extracts subject + body
- Handles MIME & decoding

### CLI for Training & Inference

```bash
python main.py --mode train
python main.py --mode classify-inbox
python main.py --mode classify-text
```

### Production-like project structure

- Modular ML architecture  
- Environment-based credentials  
- Artifact directory for models  
- Easy extensibility (e.g., transformers)



## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate      # macOS / Linux
# .venv\Scripts\activate     # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## IMAP / Gmail Setup

Create a `.env` file in the project root:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_APP_PASSWORD=your_app_password_here
IMAP_SERVER=imap.gmail.com
```

For Gmail, ensure:

- IMAP is enabled  
- You created an **App Password** under *Security → App passwords*

---

## Training Data Format

Create a CSV at `data/emails.csv` with columns:

| text | job_label | urgency_label | sentiment_label |
|------|-----------|---------------|-----------------|

### Labels

**Job category:**

```text
interview, recruiter_outreach, offer, rejection, spam, other
```

**Urgency:**

```text
urgent, not_urgent
```

**Sentiment:**

```text
positive, neutral, negative
```

### Example rows (conceptual)

```csv
"We’d like to schedule your technical interview",interview,urgent,positive
"Unfortunately we decided not to move forward",rejection,not_urgent,negative
"Thank you for applying. We will get back to you soon.",other,not_urgent,neutral
```

---

## Train the Models

```bash
python main.py --mode train --data data/emails.csv
```

This generates 3 models in:

```text
models/artifacts/
  ├── job_category_model.pkl
  ├── urgency_model.pkl
  └── sentiment_model.pkl
```

---

## Classify Inbox Emails

Fetch and classify the last 10 emails:

```bash
python main.py --mode classify-inbox --limit 10
```

For each email, the script prints:

- Predicted job category  
- Predicted urgency  
- Predicted sentiment  
- Probability distributions for each task  

---

## Classify Custom Text

You can test the models on arbitrary text:

```bash
python main.py --mode classify-text --text "We are pleased to offer you a position as a Data Scientist."
```

---

## How It Works (ML Architecture)

Each classification task is trained independently:

### 1. TF-IDF Vectorizer

- Converts text to numerical features  
- Uses bi-grams via `ngram_range=(1, 2)`  
- Limits vocabulary size for efficiency  

### 2. Logistic Regression

- Strong linear baseline  
- Probabilistic predictions  
- Supports multi-class tasks  
- Fast training and inference  

### 3. sklearn Pipeline

```text
TF-IDF → LogisticRegression → Probabilities
```

You can easily replace Logistic Regression with:

- SVM, RandomForest, Gradient Boosting  
- Precomputed transformer embeddings  
- Fine-tuned neural models  

---

## Example Output

```text
Job category : interview
Urgency      : urgent
Sentiment    : positive

-- Probabilities --
Job category:
  interview             0.87
  recruiter_outreach    0.03
  offer                 0.02
  rejection             0.01
  spam                  0.01
  other                 0.06

Urgency:
  urgent                0.91
  not_urgent            0.09

Sentiment:
  positive              0.74
  neutral               0.21
  negative              0.05
```

---

## Future Enhancements

Potential roadmap items:

- Migrate to **transformer-based embeddings** (e.g., Sentence-BERT)  
- Add a **Streamlit dashboard** for interactive email exploration  
- Containerize with **Docker**  
- Use **MLflow** or **Weights & Biases** for experiment tracking  
- Add **unit tests** and CI (GitHub Actions)  
- Use OAuth2-based Gmail API instead of raw IMAP + app passwords  

---

