from app import db
from datetime import datetime

class Folder(db.Model):
    """Represents a folder to be monitored for log files."""
    id = db.Column(db.Integer, primary_key=True)
    path = db.Column(db.String(256), index=True, unique=True)
    frequency = db.Column(db.Integer, default=60)  # in minutes
    log_summaries = db.relationship('LogSummary', backref='folder', lazy='dynamic')

    def __repr__(self):
        return f'<Folder {self.path}>'

class LogSummary(db.Model):
    """Represents a summary of logs found in a folder at a specific time."""
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    success_count = db.Column(db.Integer, default=0)
    failure_count = db.Column(db.Integer, default=0)
    folder_id = db.Column(db.Integer, db.ForeignKey('folder.id'))

    def __repr__(self):
        return f'<LogSummary {self.date} S:{self.success_count} F:{self.failure_count}>'

class SmtpConfig(db.Model):
    """Represents the SMTP server configuration for sending emails."""
    id = db.Column(db.Integer, primary_key=True)
    server = db.Column(db.String(128))
    port = db.Column(db.Integer)
    use_tls = db.Column(db.Boolean, default=True)
    username = db.Column(db.String(128))
    password = db.Column(db.String(128))
    sender_email = db.Column(db.String(128))
    recipient_email = db.Column(db.String(128)) # Recipient for daily summaries

    def __repr__(self):
        return f'<SmtpConfig {self.server}>'

class EmailTemplate(db.Model):
    """Represents a customizable email template."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True)
    subject = db.Column(db.String(128))
    body = db.Column(db.Text)

    def __repr__(self):
        return f'<EmailTemplate {self.name}>'
