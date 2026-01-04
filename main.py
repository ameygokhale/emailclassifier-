import argparse
from pathlib import Path
from dotenv import load_dotenv
from email_reader import EmailReader
from models.classifier import EmailClassifier
from constants import DATA_DIR

load_dotenv()

def print_result(res):
    print("\nJob category:",res.job_category)
    print("Urgency:",res.urgency)
    print("Sentiment:",res.sentiment)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--mode",required=True,choices=["train","classify-inbox","classify-text"])
    p.add_argument("--data")
    p.add_argument("--limit",type=int,default=10)
    p.add_argument("--text")
    a=p.parse_args()

    clf=EmailClassifier()

    if a.mode=="train":
        clf.train(Path(a.data))
        print("Training complete.")

    elif a.mode=="classify-inbox":
        reader=EmailReader.from_env()
        emails=reader.fetch_recent_emails(a.limit)
        for e in emails:
            text=f"{e.subject}\n{e.body}"
            r=clf.predict(text)
            print_result(r)

    elif a.mode=="classify-text":
        r=clf.predict(a.text)
        print_result(r)

if __name__=="__main__":
    main()
