import smtplib
from email.mime.text import MIMEText
from app.models import SmtpConfig
from flask import render_template_string

def send_email(to, subject, template, **kwargs):
    """
    Sends an email using the configured SMTP settings.

    :param to: Recipient's email address.
    :param subject: Email subject.
    :param template: Jinja2 template for the email body.
    :param kwargs: Keyword arguments to pass to the template.
    """
    config = SmtpConfig.query.first()
    if not config:
        print("Error: SMTP is not configured.")
        return

    # Render the email body using a Jinja2 template string
    body = render_template_string(template, **kwargs)

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = config.sender_email
    msg['To'] = to

    try:
        # Connect to the SMTP server and send the email
        with smtplib.SMTP(config.server, config.port) as server:
            if config.use_tls:
                server.starttls()
            if config.username and config.password:
                server.login(config.username, config.password)
            server.sendmail(config.sender_email, [to], msg.as_string())
        print(f"Email sent to {to}")
    except Exception as e:
        print(f"Error sending email: {e}")
