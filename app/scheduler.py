from apscheduler.schedulers.background import BackgroundScheduler
from app.models import Folder, LogSummary, SmtpConfig, EmailTemplate
from app import db
from app.email import send_email
import os
import datetime

def send_daily_summary(app):
    """
    Sends a daily summary email with all log activities from the last 24 hours.
    This job is scheduled to run once a day.
    """
    with app.app_context():
        print("Running daily summary email job.")
        config = SmtpConfig.query.first()
        if not config or not config.recipient_email:
            print("Skipping daily summary: No recipient configured.")
            return

        template = EmailTemplate.query.filter_by(name="Daily Summary").first()
        if not template:
            print("Skipping daily summary: 'Daily Summary' template not found.")
            return

        one_day_ago = datetime.datetime.utcnow() - datetime.timedelta(days=1)
        summaries = LogSummary.query.filter(LogSummary.date > one_day_ago).all()

        if not summaries:
            print("No log summaries to send for the daily email.")
            return

        send_email(
            to=config.recipient_email,
            subject=template.subject,
            template=template.body,
            summaries=summaries
        )

def scan_folder(app, folder):
    """
    Scans a single folder for .log files, counts success/error keywords,
    and saves a summary to the database.
    """
    with app.app_context():
        print(f"Scanning folder: {folder.path}")
        if not os.path.isdir(folder.path):
            print(f"Error: Folder not found at {folder.path}")
            return

        total_success = 0
        total_failure = 0

        for filename in os.listdir(folder.path):
            if filename.endswith(".log"):
                filepath = os.path.join(folder.path, filename)
                try:
                    with open(filepath, 'r') as f:
                        for line in f:
                            if "SUCCESS" in line:
                                total_success += 1
                            elif "ERROR" in line:
                                total_failure += 1
                except Exception as e:
                    print(f"Error reading file {filepath}: {e}")

        if total_success > 0 or total_failure > 0:
            summary = LogSummary(
                success_count=total_success,
                failure_count=total_failure,
                folder_id=folder.id
            )
            db.session.add(summary)
            db.session.commit()
            print(f"Saved summary for {folder.path}: S={total_success}, F={total_failure}")
        else:
            print(f"No new logs found for {folder.path}")

def start_scheduler(app):
    """
    Initializes and starts the background scheduler.
    It schedules a job for each configured folder and a daily summary email job.
    """
    scheduler = BackgroundScheduler()
    with app.app_context():
        # Schedule a job for each configured folder
        folders = Folder.query.all()
        for folder in folders:
            scheduler.add_job(
                lambda f=folder: scan_folder(app, f),
                'interval',
                minutes=folder.frequency,
                id=f'scan_folder_{folder.id}',
                replace_existing=True
            )

        # Add the daily summary job. This job runs once a day.
        scheduler.add_job(
            func=send_daily_summary,
            trigger='cron',
            args=[app],
            hour=8, # 8:00 AM daily
            id='daily_summary_email',
            replace_existing=True
        )

    if not scheduler.running:
        scheduler.start()
    print("Scheduler started.")
