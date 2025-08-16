# Log Monitoring and Reporting Tool

This is a web application for monitoring logs from multiple folder locations, summarizing successes and failures, and providing notifications via email.

## Features

*   **Web-based Dashboard**: A central dashboard displays a summary of log activities, including tables and charts for daily job summaries.
*   **Folder Monitoring**: Configure multiple folder locations to be monitored for `.log` files. The monitoring frequency is configurable per folder.
*   **Log Analysis**: The application scans log files for "SUCCESS" and "ERROR" keywords to generate summaries.
*   **Email Notifications**:
    *   Configure SMTP settings to enable email notifications.
    *   Create and manage email templates for customized notifications.
    *   Receive a daily summary email of all log activities.
*   **Error Alerts**: Flash cards appear on the main dashboard to highlight any recent job failures.

## Technology Stack

*   **Backend**: Python with Flask
*   **Database**: SQLite
*   **Frontend**: HTML, CSS, JavaScript (with Chart.js)
*   **Scheduling**: APScheduler for background tasks

## Getting Started

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Initialize the Database**:
    ```bash
    export FLASK_APP=run.py
    flask db upgrade
    ```

3.  **Run the Application**:
    ```bash
    flask run
    ```
    The application will be available at `http://127.0.0.1:5000`.

## How to Use

1.  **Configure Folders**: Navigate to the "Configure Folders" page and add the absolute paths to the folders you want to monitor.
2.  **Configure SMTP**: Go to "SMTP Settings" to set up your email server for notifications.
3.  **Create Email Templates**: Visit "Email Templates" to create a template named "Daily Summary" which will be used for daily reports.
4.  **View Dashboard**: The main dashboard will update automatically based on the log scanning schedule.