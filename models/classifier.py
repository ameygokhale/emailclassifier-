import joblib
import pandas as pd
from pathlib import Path
from dataclasses import dataclass
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from constants import *

@dataclass
class EmailClassificationResult:
    job_category: str
    urgency: str
    sentiment: str
    job_proba: dict
    urgency_proba: dict
    sentiment_proba: dict

class EmailClassifier:
    def __init__(self):
        self.job=None
        self.urg=None
        self.sent=None
        self._load()

    def _load(self):
        if JOB_MODEL_PATH.exists(): self.job=joblib.load(JOB_MODEL_PATH)
        if URGENCY_MODEL_PATH.exists(): self.urg=joblib.load(URGENCY_MODEL_PATH)
        if SENTIMENT_MODEL_PATH.exists(): self.sent=joblib.load(SENTIMENT_MODEL_PATH)

    @property
    def trained(self): return self.job and self.urg and self.sent

    def train(self,csv_path:Path):
        df=pd.read_csv(csv_path)
        X=df["text"].astype(str)

        self.job=Pipeline([("tfidf",TfidfVectorizer(max_features=10000,ngram_range=(1,2))),
                           ("clf",LogisticRegression(max_iter=200))])
        self.job.fit(X,df["job_label"])
        joblib.dump(self.job,JOB_MODEL_PATH)

        self.urg=Pipeline([("tfidf",TfidfVectorizer(max_features=10000,ngram_range=(1,2))),
                           ("clf",LogisticRegression(max_iter=200))])
        self.urg.fit(X,df["urgency_label"])
        joblib.dump(self.urg,URGENCY_MODEL_PATH)

        self.sent=Pipeline([("tfidf",TfidfVectorizer(max_features=10000,ngram_range=(1,2))),
                           ("clf",LogisticRegression(max_iter=200))])
        self.sent.fit(X,df["sentiment_label"])
        joblib.dump(self.sent,SENTIMENT_MODEL_PATH)

    def _p(self,model,text,labels):
        proba=model.predict_proba([text])[0]
        classes=model.named_steps["clf"].classes_
        out={l:0 for l in labels}
        for c,p in zip(classes,proba): out[c]=float(p)
        return out

    def predict(self,text:str):
        j=self._p(self.job,text,JOB_LABELS)
        u=self._p(self.urg,text,URGENCY_LABELS)
        s=self._p(self.sent,text,SENTIMENT_LABELS)
        return EmailClassificationResult(
            max(j,key=j.get),max(u,key=u.get),max(s,key=s.get),j,u,s)
