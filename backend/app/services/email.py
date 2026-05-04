import smtplib
from email.message import EmailMessage


def send_email(host: str, port: int, user: str, password: str, subject: str, recipient: str, body: str):
    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = user
    message["To"] = recipient
    message.set_content(body)

    with smtplib.SMTP(host, port, timeout=10) as connection:
        connection.starttls()
        connection.login(user, password)
        connection.send_message(message)
