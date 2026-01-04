import os, imaplib, email
from dataclasses import dataclass
from email.header import decode_header

@dataclass
class EmailMessageData:
    subject: str
    body: str
    sender: str
    to: str
    date: str
    uid: str

class EmailReader:
    def __init__(self, imap_server, email_address, app_password, folder="INBOX"):
        self.imap_server=imap_server
        self.email_address=email_address
        self.app_password=app_password
        self.folder=folder

    @classmethod
    def from_env(cls):
        email_address=os.getenv("EMAIL_ADDRESS")
        app_password=os.getenv("EMAIL_APP_PASSWORD")
        imap=os.getenv("IMAP_SERVER","imap.gmail.com")
        if not email_address or not app_password:
            raise RuntimeError("Missing EMAIL_ADDRESS or EMAIL_APP_PASSWORD env vars.")
        return cls(imap,email_address,app_password)

    def _connect(self):
        mail=imaplib.IMAP4_SSL(self.imap_server)
        mail.login(self.email_address,self.app_password)
        return mail

    def fetch_recent_emails(self,limit=20):
        mail=self._connect()
        try:
            mail.select(self.folder)
            status,data=mail.search(None,"ALL")
            ids=data[0].split()[-limit:]

            out=[]
            for i in ids:
                status, msg_data = mail.fetch(i,"(RFC822)")
                raw=msg_data[0][1]
                msg=email.message_from_bytes(raw)

                def dec(v):
                    if not v: return ""
                    parts=decode_header(v)
                    o=[]
                    for p,enc in parts:
                        if isinstance(p,bytes):
                            o.append(p.decode(enc or "utf-8","ignore"))
                        else:
                            o.append(p)
                    return " ".join(o)
                subject=dec(msg.get("Subject"))
                sender=msg.get("From","")
                to=msg.get("To","")
                date=msg.get("Date","")

                body=""
                if msg.is_multipart():
                    for part in msg.walk():
                        if part.get_content_type()=="text/plain" and "attachment" not in str(part.get("Content-Disposition","")).lower():
                            payload=part.get_payload(decode=True)
                            if payload:
                                body=payload.decode(part.get_content_charset() or "utf-8","ignore")
                                break
                else:
                    payload=msg.get_payload(decode=True)
                    if payload:
                        body=payload.decode(msg.get_content_charset() or "utf-8","ignore")

                out.append(EmailMessageData(subject,body,sender,to,date,i.decode()))
            return out
        finally:
            try: mail.close()
            except: pass
            mail.logout()
