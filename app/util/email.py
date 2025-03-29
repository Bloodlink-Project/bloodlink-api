import smtplib, ssl
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from app.core.config import configs

host = configs.EMAIL_HOST
port = configs.EMAIL_PORT

user = configs.EMAIL_HOST_USER
password = configs.EMAIL_HOST_PASSWORD

# Create a secure SSL context
context = ssl.create_default_context()


def send_email(
    receiver_email: str,
    subject: str,
    body: str,
):
    message = f"""\
Subject: {subject}
{body}"""

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(user, password)
        server.sendmail(user, receiver_email, message)


def send_registration_email(receiver_email: str, registration_link: str):
    subject = "Complete Your Registration"

    # Plain text version (fallback)
    text_body = f"""
    Welcome!
    
    Thank you for signing up. Please complete your registration by clicking the link below:
    {registration_link}
    
    If you didn't request this, please ignore this email.
    """

    # HTML version
    html_body = f"""
    <html>
    <body>
        <h2>Welcome!</h2>
        <p>Thank you for signing up. Please complete your registration by clicking the button below:</p>
        <p><a href="{registration_link}" style="background-color: #4CAF50; color: white; padding: 10px 20px; text-decoration: none; display: inline-block; border-radius: 5px;">Complete Registration</a></p>
        <p>If you didn't request this, please ignore this email.</p>
    </body>
    </html>
    """

    message = MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = user
    message["To"] = receiver_email

    message.attach(MIMEText(text_body, "plain"))
    message.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(user, password)
        server.sendmail(user, receiver_email, message.as_string())


def send_password_reset_email(receiver_email: str, reset_link: str):
    subject = "Reset Your Password"

    # Plain text version (fallback)
    text_body = f"""
    Password Reset Request
    
    We received a request to reset your password. Click the link below to set a new password:
    {reset_link}
    
    If you didn't request this, you can safely ignore this email.
    """

    # HTML version
    html_body = f"""
    <html>
    <body>
        <h2>Password Reset Request</h2>
        <p>We received a request to reset your password. Click the button below to set a new password:</p>
        <p><a href="{reset_link}" style="background-color: #FF5733; color: white; padding: 10px 20px; text-decoration: none; display: inline-block; border-radius: 5px;">Reset Password</a></p>
        <p>If you didn't request this, you can safely ignore this email.</p>
    </body>
    </html>
    """

    message = MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = user
    message["To"] = receiver_email

    message.attach(MIMEText(text_body, "plain"))
    message.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(user, password)
        server.sendmail(user, receiver_email, message.as_string())
