from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from app import routes, models
    app.register_blueprint(routes.bp)

    with app.app_context():
        # Create a default email template if it doesn't exist
        if not models.EmailTemplate.query.filter_by(name="Daily Summary").first():
            subject = "Daily Log Summary Report"
            body = """
<h1>Daily Log Summary</h1>
<p>Here is the summary of log activities for the past 24 hours:</p>
<table border="1" cellpadding="5" cellspacing="0">
    <thead>
        <tr>
            <th>Folder Path</th>
            <th>Successes</th>
            <th>Failures</th>
            <th>Timestamp</th>
        </tr>
    </thead>
    <tbody>
        {% for summary in summaries %}
        <tr>
            <td>{{ summary.folder.path }}</td>
            <td>{{ summary.success_count }}</td>
            <td>{{ summary.failure_count }}</td>
            <td>{{ summary.date.strftime('%Y-%m-%d %H:%M:%S') }}</td>
        </tr>
        {% endfor %}
    </tbody>
</table>
            """
            template = models.EmailTemplate(name="Daily Summary", subject=subject, body=body)
            db.session.add(template)
            db.session.commit()

    from app.scheduler import start_scheduler
    start_scheduler(app)

    return app
