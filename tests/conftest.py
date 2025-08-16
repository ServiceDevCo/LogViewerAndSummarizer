import pytest
from app import create_app, db
from app.models import Folder, SmtpConfig, EmailTemplate
from config import Config
import os

class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite://' # Use in-memory SQLite database for tests
    WTF_CSRF_ENABLED = False # Disable CSRF forms for tests

@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def runner(app):
    return app.test_cli_runner()
