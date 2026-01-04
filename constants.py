from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models" / "artifacts"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

JOB_MODEL_PATH = MODELS_DIR / "job_category_model.pkl"
URGENCY_MODEL_PATH = MODELS_DIR / "urgency_model.pkl"
SENTIMENT_MODEL_PATH = MODELS_DIR / "sentiment_model.pkl"

JOB_LABELS = ["interview","recruiter_outreach","offer","rejection","spam","other"]
URGENCY_LABELS = ["not_urgent","urgent"]
SENTIMENT_LABELS = ["negative","neutral","positive"]
