from gmail_auth import authenticate_gmail
from send_email import send_email

creds = authenticate_gmail()

receiver = input("Recruiter Email: ")

subject = "Application for Java Developer Contract Position"

body = """
Dear Recruiter,

I hope you are doing well.

I am writing to express my interest in the Java Developer Contract position.

Please find my resume attached.

Looking forward to hearing from you.

Regards,
Siddhi Jain
"""

send_email(
    creds,
    receiver,
    subject,
    body,
    "resume.pdf"
)