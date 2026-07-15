import os
import base64
from email.message import EmailMessage
from googleapiclient.discovery import build


def send_email(creds, receiver, subject, body, resume_path):
    service = build("gmail", "v1", credentials=creds)

    message = EmailMessage()

    message["To"] = receiver
    message["Subject"] = subject
    message.set_content(body)

    # Debugging
    print("Resume path:", resume_path)
    print("File size:", os.path.getsize(resume_path), "bytes")

    with open(resume_path, "rb") as f:
        file_data = f.read()

    message.add_attachment(
        file_data,
        maintype="application",
        subtype="pdf",
        filename="Resume.pdf"
    )

    encoded = base64.urlsafe_b64encode(message.as_bytes()).decode()

    service.users().messages().send(
        userId="me",
        body={"raw": encoded}
    ).execute()

    print("Email Sent Successfully!")