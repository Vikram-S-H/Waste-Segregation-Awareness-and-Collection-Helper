"""Free Gmail SMTP delivery for account verification and password OTPs."""
import os
import smtplib
import ssl
from email.message import EmailMessage


def _mail_settings():
    username = os.environ.get("MAIL_USERNAME", "").strip()
    app_password = os.environ.get("MAIL_APP_PASSWORD", "").replace(" ", "").strip()
    server = os.environ.get("MAIL_SERVER", "smtp.gmail.com").strip() or "smtp.gmail.com"
    try:
        port = int(os.environ.get("MAIL_PORT", "587"))
    except ValueError:
        port = 587
    sender = os.environ.get("MAIL_DEFAULT_SENDER", "").strip() or username
    return server, port, username, app_password, sender


def email_is_configured():
    server, port, username, app_password, sender = _mail_settings()
    return server == "smtp.gmail.com" and port in (465, 587) and bool(username and app_password and sender)


def send_otp_email(recipient, otp, purpose):
    """Send a short-lived OTP. Returns (success, safe_user_message)."""
    server, port, username, app_password, sender = _mail_settings()
    if not email_is_configured():
        return False, "Email is not configured. Add your Gmail address and App Password to the project's .env file."

    purpose_text = {
        "registration": "verify your email address and complete registration",
        "password_reset": "reset your Waste Helper account password",
        "change_password": "change your Waste Helper account password",
        "email_update": "verify the email address added to your account",
    }.get(purpose, "verify your Waste Helper account")

    message = EmailMessage()
    message["Subject"] = "Your Waste Helper verification code"
    message["From"] = sender
    message["To"] = recipient
    message.set_content(
        f"Your Waste Segregation Awareness and Collection Helper OTP is: {otp}\n\n"
        f"Use this code to {purpose_text}. It expires in 10 minutes.\n\n"
        "Do not share this code with anyone. If you did not request it, you can ignore this email.\n\n"
        "Waste Helper Support"
    )

    try:
        context = ssl.create_default_context()
        if port == 465:
            with smtplib.SMTP_SSL(server, port, timeout=15, context=context) as smtp:
                smtp.login(username, app_password)
                smtp.send_message(message)
        else:
            with smtplib.SMTP(server, port, timeout=15) as smtp:
                smtp.ehlo()
                smtp.starttls(context=context)
                smtp.ehlo()
                smtp.login(username, app_password)
                smtp.send_message(message)
    except (OSError, smtplib.SMTPException):
        return False, "We could not send the email. Check your Gmail SMTP settings and App Password, then try again."
    return True, "OTP sent successfully."
