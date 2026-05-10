import smtplib
import os
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()  # 🔥 THIS WAS MISSING

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(to_email, subject, body, logger):

    if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
        logger.error("Missing EMAIL credentials")
        return "FAILED: Missing credentials"

    msg = EmailMessage()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        logger.info(f"Email sent to {to_email}")
        return "SUCCESS"

    except Exception as e:
        logger.error(str(e))
        return f"FAILED: {str(e)}"